"""Vạn Bảo to the north and to the south of lane 32, as far as one can walk: the clinic's shutter and the café before the north wing, houses 37 and 35 across from them, the mouth of lane 49 with house 51, the grocer's south of number 34.
Placed by two more street pictures of April 2017, 13 m south and 17 m north of the first (geo/svfit2.py, svc.py); the corner of lane 49 after the film of June 2013 (3109: 249-260 s), where the seven-storey house at the end of that lane did not
stand yet. The boards say what kind of shop it was in 2017; their names and numbers are left out, and which of them were there in 2013 nobody can tell from the film: all that side is behind leaves."""
from kit import *; from things_out import *; import json, plants, mats
from plants import tree, bush, hang
from quarter import skin, block, rail, balus, gable, hip, wire, dress
from streetside import FX, KX
from shops import shutter, lattice, room
M = mats.M; g = -13.4; BO = json.load(open('/home/claude/vb/make/boards.json')); PL, CO, ST = 'pl', 'concrete', 'stucco'
M.update(wall51=dict(map='wall51', color='#ffffff', tile=[1, 1], clamp=True, rough=.92)); M.update(boards=dict(map='boards', color='#ffffff', tile=[1, 1], clamp=True, rough=.5))
def sign(k, n, a, b, c, d, lm=0): u0, v0, u1, v1 = BO[n]; k.quad(a, b, c, d, 'boards', [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], lm=lm)
def on(k, p, q, y=0.):
    """a drawing board standing on the line from p to q (x, z): x along it, z out to its right hand (from north to south: out to the west)"""
    p, q = np.array(p, float), np.array(q, float); d = (q - p) / np.linalg.norm(q - p); m = np.eye(4); m[:3, 0] = d[0], 0, d[1]; m[:3, 2] = -d[1], 0, d[0]; m[:3, 3] = p[0], y, p[1]; return k.at(m=m)
def bars(k, x0, x1, y0, y1, z, c, dx=.11, t=.014, rows=()):
    [k.box(x, y0, z - t / 2, x + t, y1, z + t / 2, c, lm=0) for x in np.arange(x0, x1 - t, dx)]; [k.box(x0, y, z - t, x1, y + .035, z + t, c, lm=0) for y in (y0, y1 - .035, *rows)]
def lozenge(k, x, y, w, h, z, c, r=.012): k.tube([(x, y + h / 2, z), (x + w / 2, y + h, z), (x + w, y + h / 2, z), (x + w / 2, y, z), (x, y + h / 2, z)], r, c, n=4, caps=False)
def ring_(k, x, y, r, z, c, t=.011): k.tube([(x + r * np.cos(a), y + r * np.sin(a), z) for a in np.linspace(0, 6.283, 11)], t, c, n=4, caps=False)
def pane(k, x, y, w, h, z=.0, trim='pl#dfe2e0', glass='gl#39444a', n=2, shut=None):
    k.box(x, y, z - .02, x + w, y + h, z + .012, glass, lm=5); [k.box(q, y, z, q + .045, y + h, z + .045, trim, lm=0) for q in np.linspace(x, x + w - .045, n + 1)]; [k.box(x, q, z, x + w, q + .045, z + .04, trim, lm=0) for q in (y, y + h - .045)]; k.box(x - .08, y - .08, z - .02, x + w + .08, y - .01, z + .1, 'stucco#d5d2c8', lm=0)
    if shut: [(k.box(a, y, z + .02, a + w * .5, y + h, z + .055, shut, lm=8), [k.box(a + .04, y + .06 + i * .07, z + .055, a + w * .5 - .04, y + .075 + i * .07, z + .064, 'pl#3a2a24', lm=0) for i in range(int((h - .1) / .07))]) for a in (x, x + w * .5)]
# ───────────────────────────────────────────────────────────── to the north
def north(k):
    P1, P0 = g + .12, g + .10; rng = np.random.default_rng(71)
    with k.light(10):
        # the clinic's shutter: one room of plaster under a board as tall as itself
        with k.at(m=np.array([[0, 0, 1, 18.3], [0, 1, 0, P1], [-1, 0, 0, -13.45], [0, 0, 0, 1.]])):   # x to the north, z out to the street
            w = 4.4; k.box(0, 0, -3.1, w, 2.95, -.12, 'stucco#b9af9a', lm=6); [k.box(x, 0, -.14, x + v, 3.0, .02, 'stucco#cfc5a8', lm=8) for x, v in ((0, .28), (3.05, .30), (w - .2, .2))]; shutter(k, .36, 2.98, 2.55, 'pl#a7abaa', -.02); k.box(3.4, 0, -.1, w - .22, 2.6, -.04, 'stucco#c9bfa4', lm=8)
            sign(k, 'clinic', (.72, 2.28, .34), (3.22, 2.28, .34), (3.22, 5.05, .44), (.72, 5.05, .44), 10); k.quad((3.22, 2.28, .32), (.72, 2.28, .32), (.72, 5.05, .42), (3.22, 5.05, .42), 'mt#7a7f80', lm=4); [k.tube([(x, 3.0, -.3), (x, 4.8, .40)], .018, 'mt#5a5e60', n=5) for x in (.9, 3.05)]
            skin(k, [(-.2, 3.05, -3.2), (w + .2, 3.05, -3.2), (w + .2, 2.98, .1), (-.2, 2.98, .1)], None, (1, 30, 0), 'tin#8a7f74', 6); k.box(-.1, 0, -.02, w + .3, .10, .5, 'concrete#a8a39a', lm=8)
        # the café: set back behind a brown fascia, two red lanterns, glass at its door, bikes on the six-sided stones
        with k.at(m=np.array([[0, 0, 1, 17.72], [0, 1, 0, P1], [-1, 0, 0, -17.35], [0, 0, 0, 1.]])):
            w = 5.4; k.box(0, 0, -1.9, .1, 3.1, .0, 'stucco#d8cfae'); k.box(0, 0, -.12, .98, 3.1, .0, 'stucco#d9d0b0', lm=10); sign(k, 'land', (.08, .12, .03), (.9, .12, .03), (.9, 2.6, .03), (.08, 2.6, .03), 8)
            with k.at(1.0): room(k, 0, 2.6, 2.75, 1.75, 'stucco#b88f6a', 'terracotta#b8725a'); [k.box(x, .02, -.05, x + .05, 2.72, .0, 'pl#4a332a', lm=0) for x in (0, .86, 1.72, 2.55)]; k.quad((.05, .4, -.025), (.86, .4, -.025), (.86, 2.7, -.025), (.05, 2.7, -.025), 'glass', lm=0, two=True) if 'glass' in M else None; k.box(.2, 0, -1.4, .9, .74, -.7, 'wood#6a452f' if 'wood' in M else 'mt#6a452f', r=.02, lm=0); [k.box(1.1 + i * .5, 0, -1.3 + i * .2, 1.42 + i * .5, .42, -.98 + i * .2, 'pl#b8322a', r=.02, lm=0) for i in range(3)]
            k.box(3.6, 0, -.5, w, 1.1, .02, 'mt#9a5a44', lm=22); [k.box(3.6, .02 + j * .078, .02, w, .03 + j * .078, .024, 'mt#c4b7a6', lm=0) for j in range(14)]; k.box(3.6, 1.1, -.5, w, 3.1, .0, 'stucco#cdc2a6', lm=10)
            for i in range(4): x = 3.75 + (i % 2) * .6; y = 1.25 + (i // 2) * .75; k.box(x, y, .0, x + .5, y + .66, .02, 'pa' + ('#d9e0da', '#c94a3a', '#e8d9b0', '#6a9ab0')[i], lm=0)
            sign(k, 'cafe', (-.12, 2.66, .72), (5.55, 2.66, .72), (5.55, 4.38, .62), (-.12, 4.38, .62), 12); k.quad((5.55, 2.66, .69), (-.12, 2.66, .69), (-.12, 4.38, .59), (5.55, 4.38, .59), 'mt#2f2622', lm=4); skin(k, [(-.1, 2.95, .66), (w + .1, 2.95, .66), (w + .1, 3.2, -1.95), (-.1, 3.2, -1.95)], None, (2, 40, 0), 'tin#6f6258', 6); skin(k, [(-.1, 2.93, .66), (w + .1, 2.93, .66), (w + .1, 3.18, -1.95), (-.1, 3.18, -1.95)], None, (2, -40, 0), 'mt#7a6a5a', 6)
            for x in (1.15, 3.35): k.ball(x, 2.26, .45, .21, 'cl#b8261e', 14, 9, .86); k.cyl((x, 2.42, .45), (x, 2.48, .45), .10, 'mt#c9a13a', n=10); k.cyl((x, 2.0, .45), (x, 2.06, .45), .10, 'mt#c9a13a', n=10); k.cyl((x, 2.48, .45), (x, 2.66, .45), .008, 'mt#2a2a2a', n=4); [k.box(x + dx - .006, 1.78, .445, x + dx + .006, 2.0, .455, 'cl#c9a13a', lm=0) for dx in (-.04, 0, .04)]
        # after it a dark shop under the same brown fascia; the ward's guard post follows (vb2.west_north)
        with k.at(m=np.array([[0, 0, 1, 17.45], [0, 1, 0, P1], [-1, 0, 0, -22.95], [0, 0, 0, 1.]])):
            w = 2.75; k.box(0, 0, -2.6, .12, 2.7, .0, 'stucco#8a8378', lm=6); k.box(w - .12, 0, -2.6, w, 2.7, .0, 'stucco#8a8378', lm=6)
            with k.at(.12): room(k, 0, w - .24, 2.6, 2.27, 'stucco#5a5048', 'pave#8a8078')
            k.box(-.05, -.14, -2.4, w + .05, -.004, .05, 'pave#8a8078', lm=4)
            [k.box(x, .02, -.05, x + .04, 2.55, .0, 'pl#3a2f2a', lm=0) for x in (.12, .95, 1.8)]; k.box(-.05, 2.5, -.1, w + .05, 3.12, .62, 'mt#4a3a30', lm=8); skin(k, [(-.1, 3.12, .62), (w + .1, 3.12, .62), (w + .1, 3.3, -2.7), (-.1, 3.3, -2.7)], None, (2, 40, 0), 'tin#5f5248', 6)
            for i in range(3): k.box(.3 + i * .7, 0, -1.9, .85 + i * .7, .9 + .3 * (i % 2), -1.4, ('mt#6a452f', 'pl#8a2f2a', 'mt#4a4a4c')[i], r=.02, lm=0)
        for i, (x, z, ry, c, kd) in enumerate(((19.15, -19.9, 24, '#8a1f22', 'wave'), (19.1, -20.8, 30, '#2a3a5a', 'wave'), (19.0, -21.8, 20, '#1d1f24', 'wave'), (18.75, -24.15, 34, '#c9b23a', 'wave'))):
            with k.at(x, P1, z, ry=ry): moto(k, c, kd)
        tree(k, 18.55, -12.25, g + .1, 8.4, 3.9, 1500, 'broad', .8, 99, .17, (-.5, .2), 11, tint='#c6d2cc', bare=.42); tree(k, 18.72, -23.45, g + .1, 12.8, 4.4, 980, 'broad', .74, 142, .17, (-.3, .3), 16, tint='#cfd8bc', bare=.5); mast_(k, 18.85, -24.55); k.cyl((18.6, g, -25.55), (18.6, g + 11.5, -25.55), .065, 'pl#6f8f84', r1=.045, n=8)
        # 37: light blue plaster, a steel gate of four leaves with lozenges over it, a grille at each side; creepers fall from its terrace
        p, q = (FX(-19.6) - .10, -19.6), (FX(-14.45) - .10, -14.45)
        with on(k, p, q, P0):
            w = 5.15; B, C = 'stucco#93aec6', 'stucco#a9c0d2'; k.box(0, 0, -.4, w, 4.35, -.16, B, lm=8); [k.box(x, 0, -.2, x + v, 3.35, .0, B, lm=8) for x, v in ((0, .24), (1.02, .22), (4.02, .20), (4.95, .20))]; [k.box(x - .03, 3.15, -.2, x + v + .03, 3.32, .04, C, lm=0) for x, v in ((0, .24), (1.02, .22), (4.02, .20), (4.95, .20))]
            k.box(-.02, 3.35, -.4, w + .02, 3.52, .10, C, lm=8); k.box(0, 3.52, -.4, w, 4.12, -.02, B, lm=8); k.box(-.04, 4.12, -.4, w + .04, 4.32, .16, C, lm=8); k.box(1.24, .0, -.3, 4.02, 3.3, -.24, 'gl#26282a', lm=5); [k.box(x, 1.0, -.3, x + v, 3.1, -.22, 'gl#2e3234', lm=5) for x, v in ((.24, .78), (4.22, .73))]; S = 'pl#85776c'
            for x0, x1 in ((.26, 1.0), (4.24, 4.93)): bars(k, x0, x1, 1.02, 3.08, -.1, S, .085, .014, (1.3, 2.7)); k.box(x0 - .04, .0, -.2, x1 + .04, 1.0, -.03, B, lm=8)
            for i in range(4):
                x0 = 1.26 + i * .69; x1 = x0 + .67; bars(k, x0, x1, .06, 2.62, -.08, S, .083, .015, (.5, 1.22, 1.52, 2.3)); [ring_(k, x0 + .12 + j * .145, 1.385, .055, -.075, S) for j in range(4)]; [k.box(x0 + .10 + j * .29, a, -.088, x0 + .28 + j * .29, a + .08, -.068, S, lm=0) for j in range(2) for a in (.32, 2.42)]
            bars(k, 1.26, 4.0, 2.72, 3.22, -.08, S, 2.7, .02); [lozenge(k, 1.3 + j * .53, 2.76, .5, .42, -.075, S) for j in range(5)]
            sign(k, 'n37', (4.03, 1.75, .012), (4.21, 1.75, .012), (4.21, 1.90, .012), (4.03, 1.90, .012)); skin(k, [(-.1, 6.95, .55), (w + .1, 6.95, .55), (w + .1, 7.35, -.7), (-.1, 7.35, -.7)], None, (2, 40, 1), 'tin#3a3a3c', 6); skin(k, [(-.1, 6.93, .55), (w + .1, 6.93, .55), (w + .1, 7.33, -.7), (-.1, 7.33, -.7)], None, (2, -40, 1), 'mt#4a4744', 6)
            bush(k, .1, -.4, w - .1, .55, 4.35, 1.6, 420, 'fine', .66, 951, tint='#c9d2b0'); hang(k, (.1, .22), (w - .1, .22), 3.3, 5.6, 330, (0, 1), 'vine', .42, 952, tint='#c2cda6')
        # 35: rice porridge: a door between tiles, a board, an air conditioner; roller doors and an awning after it
        p, q = (FX(-24.7) - .10, -24.7), (FX(-19.65) - .10, -19.65)
        with on(k, p, q, P0):
            w = 5.1; k.box(0, 0, -.35, w, 3.7, -.10, 'stucco#c9bfab', lm=6); [shutter(k, .1, 2.4, 2.5, 'pl#a6a9a4', -.02)]; k.box(2.5, 0, -.12, 2.66, 3.6, .06, 'mt#b85a2c', lm=8); k.box(2.66, 0, -1.6, 3.7, 2.45, -1.5, 'stucco#8a7a62', lm=5); k.box(2.66, 0, -.1, 3.7, 2.45, -.085, 'gl#2a2622', lm=5); k.box(3.7, 0, -.12, 3.86, 2.6, .05, 'mt#b85a2c', lm=8); k.box(3.86, 0, -.1, w, 2.5, .02, 'terracotta#c98a6a', lm=10); sign(k, 'red', (3.95, .9, .035), (w - .1, .9, .035), (w - .1, 2.3, .035), (3.95, 2.3, .035), 8); sign(k, 'n35', (3.71, 2.62, .06), (3.88, 2.62, .06), (3.88, 2.75, .06), (3.71, 2.75, .06))
            sign(k, 'porridge', (2.45, 2.82, .30), (w - .05, 2.82, .30), (w - .05, 3.55, .34), (2.45, 3.55, .34), 12); k.box(2.45, 2.80, -.1, w - .05, 3.55, .29, 'mt#8a9494', lm=5); [k.box(3.0 + i * .5, 0, .25 + (i % 2) * .2, 3.4 + i * .5, .32 + .1 * i, .6 + (i % 2) * .2, 'pa#b08a5c', r=.01, lm=0) for i in range(3)]
            with k.at(4.2, 2.1, .1): acbox(k)
            skin(k, [(-.05, 2.75, .0), (2.45, 2.75, .0), (2.45, 2.35, .95), (-.05, 2.35, .95)], None, (1, 40, 1), 'cl#4a3a34', 8); skin(k, [(-.05, 2.74, .0), (2.45, 2.74, .0), (2.45, 2.34, .95), (-.05, 2.34, .95)], None, (1, -40, 1), 'cl#3a2f2a', 6)
        # the pole between 37 and 39 with its meters, and the bundle of cables that runs from pole to pole along the row
        x, z = 26.75, -14.25; k.box(x - .13, P0, z - .13, x + .13, g + 8.6, z + .13, 'concrete#a8a499', r=.02, skip='y', lm=10)
        for dy, dz, h in ((3.15, -.34, .85), (3.15, .06, 1.0), (4.35, .05, .95), (4.25, -.36, .9)): k.box(x - .30, P0 + dy, z + dz, x - .13, P0 + dy + h, z + dz + .28, 'pl#c9cac6', r=.01, lm=0); [k.box(x - .306, P0 + dy + .12 + i * .3, z + dz + .05 + j * .1, x - .30, P0 + dy + .28 + i * .3, z + dz + .12 + j * .1, 'gl#3a4044', lm=0) for i in range(2) for j in range(2)]
        poles = [(26.75, g + 6.1, -14.25), (27.2, g + 5.7, 8.0), (27.75, g + 6.3, 24.5)]; far = [(25.7, g + 6.0, -38.0), poles[0]]
        for a, b, n in ((*far, 9), (poles[0], poles[1], 11), (poles[1], poles[2], 11), (poles[2], (28.95, g + 6.3, 45.0), 9)):
            for i in range(n): o = rng.normal(size=2) * .07; wire(k, (a[0] - .14 + o[0], a[1] + o[1], a[2]), (b[0] - .14 + o[0], b[1] + o[1], b[2]), .55 + .22 * rng.random(), rng.choice([.011, .016, .022]), 11, 'mt#17171a')
    for q in ((15.2, -17.95, 18.5, -13.3, 3), (15, -23.5, 17.9, -17.9, 3), (14.5, -27.6, 17.4, -23.4, 3), (18.2, -22.3, 20.0, -19.4, 1.1), (26.55, -14.45, 26.95, -14.05, 3)): k.solid((q[0], g, q[1]), (q[2], g + q[4], q[3]))
# ───────────────────────────────────────────────────────────── lane 49 and house 51
def mast_(k, x, z, h=8.8):
    from fronts import mast; mast(k, x, z, h, meters=6, seed=31)
def lane49(k):
    CR = 'stucco#d8cfb0'; W51 = 'stucco#cfcdc6'
    with k.light(9):
        skin(k, [(27.4, g + .025, 14.7), (51, g + .025, 14.7), (51, g + .025, 24.2), (27.4, g + .025, 24.2)], None, (35, 40, 19), 'concrete#a09c94', 5)
        # the yellow house's side to the lane: brown shutters, two round-cornered balconies at the back
        with on(k, (28.9, 14.60), (42.0, 14.60)):
            for y in (-8.95, -5.75): pane(k, 2.6, y, .86, 1.5, .02, 'pl#5a3a30', 'gl#2f2622', 1, 'pl#6a4438'); k.box(2.45, y + 1.56, 0, 3.6, y + 1.66, .22, 'stucco#d9bd80', lm=0)
            for y in (-10.05, -6.75):
                k.box(4.75, y - .02, 0, 8.5, y + .14, .95, 'stucco#d9bd80', r=.02, lm=8); k.box(4.9, y + .14, -.9, 8.35, y + 2.75, -.85, 'stucco#b08a58', lm=5); k.box(4.75, y + 2.75, -.9, 8.5, y + 2.9, .1, 'stucco#d9bd80', lm=6); [k.box(x, y + .14, -.9, x + .15, y + 2.75, .03, 'stucco#d9bd80', lm=6) for x in (4.75, 8.35)]; k.box(6.3, y + .2, -.86, 7.2, y + 2.3, -.82, 'mt#5a3a30', lm=0)
                k.box(4.75, y + .80, .80, 8.5, y + .92, .97, 'stucco#dcc48c', r=.02, lm=0); [k.cyl((x, y + .14, .88), (x, y + .8, .88), .045, 'stucco#dcc48c', n=6, caps=False) for x in np.arange(4.95, 8.4, .27)]; [k.box(x, y + .8, .0, x + .12, y + .92, .9, 'stucco#dcc48c', lm=0) for x in (4.75, 8.38)]; bush(k, 5.0, .55, 6.4, .95, y + .85, .5, 60, 'broad', .4, 960 + int(-y))
            for i, c in enumerate(('#c94a5a', '#3f5a8a', '#e6e2d6', '#7a9a6a')): k.box(6.8 + i * .32, -9.0, .5, 7.05 + i * .32, -8.35, .52, 'cl' + c, lm=0)
            k.cyl((.35, g + 3, .06), (.35, -3.6, .06), .045, 'pl#b9b4a4', n=7); k.box(0, g, -.02, 11, -10.45, .015, 'stucco#c98f48', lm=6)
            with k.at(1.2, -8.4, .1): acbox(k)
        # what closes the lane, as high as the film has it: its lower floors are a guess
        with on(k, (44.6, 14.7), (44.6, 21.0)): [pane(k, x, y, 1.4, 1.5, .03, 'pl#dfe2df', 'gl#3a464a', 2) for x in (.4, 2.4, 4.4) for y in (-9.3, -6.1, -2.9)]; k.box(.4, g, .0, 2.0, g + 2.5, .05, 'pl#6a4a3a', lm=6); k.box(2.5, g + .1, .0, 5.8, g + 2.6, .05, 'pl#8a9294', lm=6); [k.box(-1.1, y, .0, 6.3, y + .16, .35, 'stucco#cfc3a0', lm=6) for y in (-10.1, -6.9, -3.7)]
        # the low cream wall with its blackboard, two posts, the green iron gate: one leaf shut, one swung in
        with on(k, (29.46, 14.7), (29.52, 16.75), g): k.box(0, 0, -.16, 2.05, 1.72, .0, CR, lm=16); k.box(-.03, 1.72, -.19, 2.08, 1.80, .03, 'stucco#c9c0a2', lm=8); k.box(.95, .32, .0, 1.85, 1.48, .03, 'gl#22262a', lm=0)
        for x, z, h in ((29.52, 16.98, 2.18), (29.76, 20.72, 2.2)): k.box(x - .22, g, z - .22, x + .22, g + h, z + .22, CR, r=.012, skip='yY', lm=18); k.box(x - .26, g + h, z - .26, x + .26, g + h + .08, z + .26, 'stucco#c9c0a2', lm=0)
        def leaf(w, c='pl#22382f', word=False):
            k.box(0, .10, -.02, w, .52, .02, c, lm=10); [k.box(x, .08, -.02, x + .045, 1.92, .02, c, lm=0) for x in (0, w - .045)]; [k.box(0, y, -.02, w, y + .04, .02, c, lm=0) for y in (.52, 1.02, 1.58, 1.88)]; [k.box(x, .54, -.007, x + .013, 1.9, .007, c, lm=0) for x in np.arange(.13, w - .08, .12)]; k.box(0, 1.62, -.012, w, 1.9, .012, c, lm=8); ring_(k, w / 2, 1.30, .10, 0, c, .009)
            if word: sign(k, 'gate', (w - .04, 1.65, -.0135), (.04, 1.65, -.0135), (.04, 1.87, -.0135), (w - .04, 1.87, -.0135))
        for (xa, za), (xb, zb), wd in (((29.78, 20.46), (29.50, 19.68), True), ((29.50, 19.66), (29.98, 18.98), False), ((29.66, 17.22), (30.46, 17.36), False)):       # four leaves, two and two; the southern pair stands half folded (January 2012)
            with k.at(xa, g, za, ry=np.degrees(np.arctan2(-(zb - za), xb - xa))): leaf(float(np.hypot(xb - xa, zb - za)), word=wd)
        k.box(29.28, g + 1.62, 16.84, 29.30, g + 1.96, 17.12, 'gl#1f2224', lm=0)
        # the wall of 51: two openings with bent iron, then its own gate across the corner
        with on(k, (29.74, 20.95), (29.88, 23.62), g):
            w = 2.67; k.box(0, 0, -.18, w, .78, .0, CR, lm=16); [k.box(x, .78, -.18, x + v, 1.68, .0, CR, lm=16) for x, v in ((0, .12), (1.28, .30), (w - .14, .14))]; k.box(-.02, 1.68, -.21, w + .02, 1.84, .03, CR, lm=10)
            for a, b in ((.12, 1.28), (1.58, w - .14)):
                n = max(2, int((b - a) / .3)); [k.tube([(a + (i + .5) * (b - a) / n + .10 * np.sin(t * 3.14 * 2) * (1 if i % 2 else -1), .78 + .9 * t, -.09) for t in np.linspace(0, 1, 7)], .009, 'mt#3a3230', n=4, caps=False) for i in range(n)]; [k.box(a, y, -.1, b, y + .02, -.08, 'mt#3a3230', lm=0) for y in (.98, 1.45)]
            for i, c in enumerate(('#d9dcd8', '#3f6fa8', '#c9c2b4', '#e4e2dc')): k.box(.2 + i * .55, .5, -.9, .65 + i * .55, 1.1 + .12 * (i % 2), -.45, 'cl' + c, r=.06, lm=0)
        with k.at(m=np.array([[1, 0, 0, 28.36], [0, 1, 0, g], [0, 0, -1, 23.84], [0, 0, 0, 1.]]) @ np.diag([1, 1, -1, 1.])):
            for i in range(2): a = i * .68; k.box(a, .08, -.02, a + .66, 1.05, .02, 'pl#5a6460', lm=12); bars(k, a, a + .66, 1.05, 2.12, .0, 'pl#54504a', .1, .014, (1.7,))
        k.box(27.9, g, 23.66, 28.34, g + 1.86, 24.1, CR, r=.01, skip='yY', lm=20); k.box(27.87, g + 1.86, 23.63, 28.37, g + 1.93, 24.13, 'stucco#c9c0a2', lm=0); sign(k, 'n51', (28.24, g + 1.42, 23.655), (28.0, g + 1.42, 23.655), (28.0, g + 1.60, 23.655), (28.24, g + 1.60, 23.655))
        # the pole at that corner, meters, a yellow and a red pipe
        x, z = 27.72, 24.5; k.box(x - .14, g, z - .14, x + .14, g + 9.2, z + .14, 'concrete#a29e93', r=.02, skip='y', lm=10); k.box(x - .34, g + 3.1, z - .18, x - .14, g + 4.0, z + .2, 'pl#c9cac6', r=.01, lm=0); k.box(x - .32, g + 2.3, z - .3, x - .14, g + 2.95, z + .02, 'pl#d9dad6', r=.01, lm=0); k.cyl((x - .2, g + 1.9, z + .1), (x - .2, g + 3.4, z + .1), .035, 'pl#d9a52a', n=8); k.tube([(x - .18, g + 1.2, z - .1), (x - .2, g + .3, z - .12), (x - .34, g + .06, z - .4)], .04, 'pl#c9502c', n=7)
        # house 51: old white plaster gone grey, a blind side with three small windows, two deep loggias to the street behind bars, a steel tank among what is kept on the roof
        x0, z0, z1 = 31.45, 24.35, 27.9; RT = -3.35
        XE, RE = 38.6, RT + .45; UV = lambda x, y: ((36.4 - x) / 4.92, abs((y + 8.2) / 4.9) if y >= -8.2 else min(1., (-8.2 - y) / 5.3))      # its picture (wall51.py) covers x 31.5–36.4 above -8.2; below that it is folded over
        for xa, xb in ((XE, 36.4), (36.4, x0)):
            for ya, yb in ((g, -8.2), (-8.2, None)):
                ta, tb = (yb, yb) if yb is not None else (RE if xa == XE else RT + .3, RT + .3 if xa == XE else RT); P_ = [(xa, ya, z0), (xb, ya, z0), (xb, tb, z0), (xa, ta, z0)]; k_ = [UV(a if a <= 36.4 else 72.8 - a, b) for a, b, _ in P_]; skin(k, P_, k_, (33, -5, -20), 'wall51', 9)
        skin(k, [(41.5, g, z0 + .4), (XE, g, z0 + .4), (XE, -4.3, z0 + .4), (41.5, -4.9, z0 + .4)], None, (38, -5, -20), 'stucco#c2c0b8', 7); block(k, 38.4, z0 + .42, 41.5, z1, g, -4.6, W51, faces='E')
        for xa, xb, ya, yb, hood in ((36.55, 37.15, -5.9, -4.55, -4.3), (36.60, 37.0, -8.95, -8.1, None), (36.7, 37.45, -12.7, -11.25, None)):
            k.box(xa, ya, z0 - .015, xb, yb, z0 + .02, 'gl#33383a', lm=0); [k.box(xa + q * (xb - xa) / 4 - .008, ya, z0 - .05, xa + q * (xb - xa) / 4 + .008, yb, z0 - .03, 'mt#5a5650', lm=0) for q in range(5)]
            if hood: k.box(xa - .25, hood, z0 - .42, xb + .22, hood + .07, z0, W51, lm=0)
        k.box(36.38, -7.86, z0 - .5, 37.85, -7.78, z0, W51, lm=0)
        with k.at(37.3, -7.76, z0 - .12, ry=180): acbox(k)
        k.box(38.7, -6.6, z0 - .4, 41.4, -6.45, z0 + .4, W51, lm=6); rail(k, (38.75, z0 - .36), (41.35, z0 - .36), -6.45, .85, None, 'pl#4a4f52', 4, .014); k.box(38.9, -6.45, z0 + .36, 41.2, -4.6, z0 + .39, 'gl#34383a', lm=5); skin(k, [(38.6, -4.2, z0 + .42), (41.6, -4.2, z0 + .42), (41.6, -4.7, z0 - .7), (38.6, -4.7, z0 - .7)], None, (38, 40, 0), 'stripes#8fa899' if 'stripes' in M else 'tin#8fa899', 8)
        for i, c in enumerate(('#d9602f', '#e6e2d6', '#3f6fa8')): k.box(39.0 + i * .5, -6.2, z0 - .36, 39.38 + i * .5, -5.45, z0 - .34, 'cl' + c, lm=0)
        with on(k, (x0, z0), (x0, z1)):
            w = z1 - z0; F_ = ((-10.3, 2.75), (-7.0, 2.75)); k.box(0, g, -.25, w, -10.3, .0, W51, lm=8); k.box(0, -4.45, -.25, w, RT, .0, W51, lm=8); k.box(0, -7.6, -.25, w, -6.2, .0, W51, lm=8); k.box(0, -10.3, -.25, w, -9.45, .0, W51, lm=8); [k.box(x, -10.3, -.25, x + .22, RT, .0, W51, lm=8) for x in (0, w - .22)]
            for y0, y1 in ((-9.45, -7.6), (-6.2, -4.45)):
                k.box(.2, y0, -2.0, w - .2, y1, -1.95, 'stucco#7d7a72', lm=4); [k.box(x, y0, -2.0, x + .06, y1, -.02, 'stucco#8a877e', lm=4) for x in (.14, w - .2)]; k.quad((.2, y1, -2), (w - .2, y1, -2), (w - .2, y1, 0), (.2, y1, 0), 'stucco#8a877e', lm=4); k.quad((.2, y0, 0), (w - .2, y0, 0), (w - .2, y0, -2), (.2, y0, -2), 'concrete#7a766c', lm=4); bars(k, .22, w - .22, y0 + .02, y1, -.10, 'mt#4a4a46', .14, .012, (y0 + .6, y0 + 1.2)); c_ = 'tin#8f918c' if y1 > -5 else 'tin#a39a86'; skin(k, [(-.1, y1 + .32, .02), (w + .1, y1 + .32, .02), (w + .1, y1 - .08, 1.0), (-.1, y1 - .08, 1.0)], None, (1, 40, 1), c_, 8); skin(k, [(-.1, y1 + .30, .02), (w + .1, y1 + .30, .02), (w + .1, y1 - .10, 1.0), (-.1, y1 - .10, 1.0)], None, (1, -40, 1), 'mt#6a665c', 5)
                for i in range(4): k.box(.5 + i * .75, y0, -1.2 - .15 * (i % 2), .95 + i * .75, y0 + .45 + .3 * ((i * 5) % 3) / 2, -.7, ('cl#8a6a4a', 'pl#5a7a9a', 'cl#b9b0a0', 'pl#9a4a3a')[i], r=.03, lm=0)
        skin(k, [(x0, RT, z0), (38.6, RT + .3, z0), (38.6, RT + .3, z1), (x0, RT, z1)], None, (33, 40, 26), 'concrete#8f8c84', 5); k.box(x0 - .03, RT, z0 - .03, x0 + .16, RT + .32, z1, W51, lm=6); k.box(x0, RT, z0 + .01, 38.6, RT + .30, z0 + .16, W51, lm=6)
        with k.at(33.0, RT + .25, 25.4, ry=20): tank(k)
        for i in range(6): k.box(34.2 + (i % 3) * .75, RT + .3, 25.2 + (i // 3) * 1.1, 34.75 + (i % 3) * .75, RT + .65 + .25 * ((i * 7) % 3) / 2, 25.9 + (i // 3) * 1.1, ('mt#7a5a44', 'pl#8a4a3a', 'concrete#8a867c', 'mt#5a6a6e', 'cl#a89a84', 'pl#4a6a8a')[i], r=.02, lm=0)
        # its white annexe, on it the green room of ribbed sheet with a red roof behind
        block(k, 31.6, z1, 40, 31.9, g, -3.5, 'stucco#d3d9dc', faces='WE')
        with on(k, (31.6, z1), (31.6, 31.9)): pane(k, 1.3, -6.6, 1.0, 1.45, .02, 'pl#e2e4e2', 'gl#3a4a50', 2, 'pl#dcdfdc')
        with k.at(31.75, -3.5, 27.95): [k.box(0, 0, a, 6.6, 1.95, b, 'tin#6f9a5c', lm=7) for a, b in ((0, .06), (4.2, 4.26))]; k.box(0, 0, 0, .06, 1.95, 4.26, 'tin#6f9a5c', lm=7); hip(k, [(-.2, -.3), (7.0, -.3), (7.0, 4.6), (-.2, 4.6)], 1.98, .7, (2.0, 2.1), (4.6, 2.1), 'tin#a03a38')
        # what grew at 51's wall in June 2013: a mass of creeper gone brown before the loggias, green below it down to the pavement
        bush(k, 28.5, 25.2, 31.0, 28.6, g + 4.0, 3.2, 420, 'fine', .55, 981, tint='#b39a86'); bush(k, 28.4, 25.4, 30.6, 29.9, g + 1.7, 2.4, 330, 'broad', .6, 982, tint='#cfd8b8'); hang(k, (27.98, 25.4), (28.05, 29.9), g + .3, g + 2.6, 150, (-1, 0), 'vine', .42, 983, tint='#c4caa8'); tree(k, 29.3, 28.6, g + .1, 8.6, 2.0, 620, 'broad', .62, 984, .1, (.2, -.3), 9, tint='#cdd8b4', bare=.4); tree(k, 29.6, 26.6, g + .1, 7.6, 1.7, 420, 'broad', .6, 985, .09, (.1, .2), 8, tint='#cdd8b4', bare=.4); k.box(28.05, g, 24.7, 28.25, g + 1.62, 28.5, 'oldwall#a9a391', lm=8)
        # the plate with the lane's name on its post at the gate (his photographs of February 2011 and January 2012)
        k.cyl((29.45, g, 20.92), (29.45, g + 2.72, 20.92), .024, 'mt#8a5a44', n=7); k.box(28.93, g + 2.42, 20.90, 29.47, g + 2.72, 20.915, 'pl#2a4f9a', lm=0); sign(k, 'ngo49', (29.46, g + 2.43, 20.895), (28.94, g + 2.43, 20.895), (28.94, g + 2.71, 20.895), (29.46, g + 2.71, 20.895))
        # the woman's stall at 49's corner, the refuse cart
        with k.at(28.35, g + .03, 15.55, ry=8): k.box(-.3, .25, -.55, .35, .95, .55, 'pl#3a5f9a', r=.02, lm=0); k.box(-.32, .95, -.57, .37, 1.0, .57, 'pl#d9dad6', lm=0); [k.box(-.2 + .2 * (i % 3), 1.0, -.45 + .3 * (i // 3), -.05 + .2 * (i % 3), 1.12 + .05 * (i % 2), -.25 + .3 * (i // 3), 'cl' + ('#d9a03a', '#c9c2b4', '#a8482e')[i % 3], lm=0) for i in range(9)]; [k.box(-.9, 0, -.5 + .5 * i, -.6, .28, -.2 + .5 * i, 'pl' + ('#b8322a', '#3a5fa0')[i % 2], r=.02, lm=0) for i in range(3)]
        with k.at(28.0, g + .03, 22.1, ry=80): k.extrude([(-.42, -.28), (.42, -.28), (.42, .28), (-.42, .28)], .28, .42, 'mt#46584c', lm=0, bottom=True); [k.quad(*q, 'mt#4c6054', lm=0, two=True) for q in (((-.42, .42, .28), (.42, .42, .28), (.52, .92, .36), (-.52, .92, .36)), ((.42, .42, -.28), (-.42, .42, -.28), (-.52, .92, -.36), (.52, .92, -.36)), ((.42, .42, .28), (.42, .42, -.28), (.52, .92, -.36), (.52, .92, .36)), ((-.42, .42, -.28), (-.42, .42, .28), (-.52, .92, .36), (-.52, .92, -.36)))]; k.quad((-.5, .84, .33), (.5, .84, .33), (.5, .84, -.33), (-.5, .84, -.33), 'cl#6a6656', lm=0); [k.ball(-.3 + .2 * i, .88, .12 * (-1) ** i, .13, 'cl' + ('#d9d6cc', '#4a5a7a', '#8a7a5a', '#c9c2b0')[i], 7, 4, .7) for i in range(4)]; [wheel(k, sx * .36, .16, sz * .3, .13, .045, False) for sx in (-1, 1) for sz in (-1, 1)]; k.tube([(.5, .86, -.3), (.8, .98, -.3), (.8, .98, .3), (.5, .86, .3)], .016, 'mt#5a5f60', n=5)
    for q in ((29.2, 14.6, 29.75, 17.2, 2), (29.5, 20.5, 30.1, 23.7, 2), (28.3, 23.7, 29.8, 24.0, 2), (27.5, 23.6, 28.5, 36.3, 2), (28.0, 15.0, 28.8, 16.1, 1.2), (27.2, 21.2, 28.6, 22.6, 1.1), (31.4, 24.3, 41, 31.6, 5), (28.9, 14, 45, 14.6, 5), (44, 14.6, 46, 24.4, 5)): k.solid((q[0], g, q[1]), (q[2], g + q[4], q[3]))
# ───────────────────────────────────────────────────────────── the grocer's, south of number 34
def house_(k, P, y0, y1, c):
    """a plain house on any outline"""
    k.extrude(P, y0, y1, 'concrete#8f8c84', lm=3, side=c)
def grocer(k):
    A, B = (21.24, 34.45), (20.36, 21.75); W_, P_, T_ = 'stucco#9fb2bd', 'stucco#8fa4b0', 'stucco#c3ced2'; P1 = g + .12; w = float(np.hypot(A[0] - B[0], A[1] - B[1])); Y = (g + 3.8, g + 7.0, g + 10.2)
    with k.light(8):
        # (the ground floor's front stands back behind the shop: under the storeys it is hollow for as far as the room goes)
        T0 = Y[0] - .93; house_(k, [(19.95, 21.8), (20.85, 34.5), (14.9, 35.8), (9.6, 36.9), (9.6, 21.8)], T0, Y[2], 'stucco#a9b0b0'); house_(k, [(16.5, 21.8), (17.3, 35.27), (14.9, 35.8), (9.6, 36.9), (9.6, 21.8)], g, T0, 'stucco#a9b0b0')
        skin(k, [(21.2, g, 34.46), (17.3, g, 35.27), (17.3, T0, 35.27), (21.2, T0, 34.46)], None, (19, g, 60), 'stucco#a9b0b0', 5); skin(k, [(20.4, g, 21.8), (16.5, g, 21.8), (16.5, T0, 21.8), (20.4, T0, 21.8)], None, (18, g, 0), 'stucco#a9b0b0', 5)
        with on(k, A, B):
            k.box(0, g, -.46, 4.2, T0, -.38, 'stucco#a9b0b0', lm=3)
            bays = ((.0, 4.75), (4.75, 8.75), (8.75, w)); rng = np.random.default_rng(41)
            k.box(0, Y[0] - .9, -.35, w, Y[2], .0, W_, lm=8); [k.box(x - .16, g, -.35, x + .16, Y[2], .10, P_, lm=8) for x in (.16, 4.75, 8.75, w - .16)]; [k.box(x - .2, y + 2.7, -.1, x + .2, y + 2.95, .16, T_, lm=0) for x in (.16, 4.75, 8.75, w - .16) for y in Y[:2]]
            k.box(-.1, Y[2], -.5, w + .1, Y[2] + .16, 1.05, T_, lm=8); [skin(k, [(a, Y[2] + .16, 1.05), (b, Y[2] + .16, 1.05), (b, Y[2] + .62, .55), (a, Y[2] + .62, .55)], None, ((a + b) / 2, 90, 60), 'tin#7f929c', 8) for a, b in ((-.1, w + .1),)]
            k.box(.4, Y[2] + .1, -2.2, w - .4, Y[2] + 2.9, -1.0, W_, lm=6); [pane(k, x, Y[2] + .9, 1.5, 1.3, -.98, 'pl#e2e4e2', 'gl#4a565c', 2) for x in (1.2, 5.6, 9.8)]
            skin(k, [(.1, Y[2] + 2.75, -.45), (w - .1, Y[2] + 2.75, -.45), (w - .1, Y[2] + 3.7, -5), (.1, Y[2] + 3.7, -5)], None, (5, 60, 0), 'tin#3f4a4c', 6); skin(k, [(.1, Y[2] + 2.73, -.45), (w - .1, Y[2] + 2.73, -.45), (w - .1, Y[2] + 3.68, -5), (.1, Y[2] + 3.68, -5)], None, (5, -60, 0), 'mt#5a6064', 4)
            for i, (a, b) in enumerate(bays):
                m = (a + b) / 2
                for j, y in enumerate(Y[:2]):
                    k.box(a + .22, y - .12, 0, b - .22, y + .02, .95, T_, r=.02, lm=8); c = 'pl#4a5a64' if j == 0 else 'pl#5a4238'; rail(k, (a + .28, .88), (b - .28, .88), y + .02, .86, None, c, 5, .022); [rail(k, (x, .05), (x, .88), y + .02, .86, None, c, 5, .022) for x in (a + .28, b - .28)]
                    k.box(a + .55, y + .04, 0, a + 1.45, y + 2.2, .05, 'pl#e6e8e6', lm=8); [k.box(a + .65, y + q, .05, a + 1.35, y + q + .8, .06, 'pl#d3d7d6', lm=0) for q in (.2, 1.2)]; k.box(a + .5, y + 2.3, 0, a + 1.5, y + 2.7, .03, 'mt#7a6650', lm=8)
                    x = b - 2.75; k.box(x, y + .55, 0, x + 1.95, y + 2.2, .04, 'gl#2f3638', lm=6); k.box(x - .05, y + 2.3, 0, x + 2.0, y + 2.7, .03, 'mt#7a6650', lm=8)
                    for q in range(4): u = x + q * .4875; [k.box(*v, 'pl#eceeec', lm=0) for v in ((u, y + .55, .03, u + .09, y + 2.2, .08), (u + .4, y + .55, .03, u + .4875, y + 2.2, .08), (u, y + .55, .03, u + .4875, y + .95, .08), (u, y + 2.08, .03, u + .4875, y + 2.2, .08))]; k.tube([(u + .09 + .155 * (1 - np.cos(t)), y + 1.75 + .30 * np.sin(t), .055) for t in np.linspace(0, np.pi, 7)], .03, 'pl#eceeec', n=4, caps=False); k.box(u + .235, y + .95, .03, u + .255, y + 2.05, .06, 'pl#eceeec', lm=0)
                with k.at(m, Y[0] - .55, .1): acbox(k)
            # the shop: open under its long board, shelves of tins and packets, fruit on steps out to the pavement
            H = Y[0] - .95 - g; h0 = g + .12
            with k.at(4.2, h0, -.1):
                room(k, 0, w - 4.4, H, 3.6, 'stucco#c9c6b8', 'terracotta#a8705a', lit=False)
                for x in (1.9, 6.3): k.box(x - .6, H - .06, -1.5, x + .6, H - .03, -1.38, 'shoplit', lm=0); k.lamp('bulbg', 0, (x, H - .25, -1.44), r=.12)
            for a in (4.5, 7.2, 10.0):
                for s in range(5): k.box(a, h0 + .25 + s * .42, -3.55, a + 2.2, h0 + .28 + s * .42, -3.1, 'pl#d9dad6', lm=0); [k.box(a + .03 + q * .155, h0 + .28 + s * .42, -3.5, a + .16 + q * .155, h0 + .28 + s * .42 + rng.uniform(.18, .34), -3.2, 'cl' + ('#c9302a', '#e2b43a', '#3a6fb0', '#e8e4d8', '#4f9a5a', '#d9703a', '#8a4a9a')[rng.integers(7)], lm=0) for q in range(14)]
            sign(k, 'grocer', (4.0, h0 + H - .1, 1.02), (w - .35, h0 + H - .1, 1.02), (w - .35, h0 + H + 1.38, 1.06), (4.0, h0 + H + 1.38, 1.06), 12); k.box(4.0, h0 + H - .1, .98, w - .35, h0 + H + 1.37, 1.01, 'pl#2f55a8', lm=5)
            k.box(8.6, h0, -.3, 8.9, h0 + H, .1, W_, lm=8)
            for a, n in ((9.1, 4), (5.0, 3)):
                for s in range(4):
                    y, zc = h0 + .18 + s * .40, .75 - s * .28; k.box(a, y, zc - .3, a + 3.4, y + .03, zc, 'pl#c9ccca', lm=0)
                    for q in range(6): c = ('#7fae4a', '#d9a03a', '#d9702a', '#b8402e', '#c9c23a', '#5a8a3a')[(q + s * 2) % 6]; k.box(a + .05 + q * .56, y + .03, zc - .28, a + .53 + q * .56, y + .12, zc - .02, 'pa#c9a878', lm=0); [k.ball(a + .17 + q * .56 + .22 * (i % 2), y + .19, zc - .21 + .13 * (i // 2), .085, 'cl' + c, 6, 4) for i in range(4)]
            for i, (x, z, c) in enumerate(((8.4, 1.12, '#2f8a5a'), (7.8, 1.15, '#b8322a'), (8.65, 1.56, '#e6e6e0'), (4.3, 1.12, '#e6e6e0'), (4.4, 1.55, '#2f8a5a'))): k.box(x, g + .004, z, x + .55, g + .34, z + .4, 'pl' + c, r=.015, lm=0)      # (on the road, at the kerb)
            # the house's own door at the south end
            k.box(.4, g + .1, -.25, 2.5, g + 3.3, -.2, 'gl#3a4448', lm=5); k.box(2.75, g + .1, -.25, 3.75, g + 3.3, -.2, 'gl#3a4448', lm=5); bars(k, 2.8, 3.7, g + .32, g + 2.9, -.05, 'pl#aeb6ba', .115, .016, (g + 1.3, g + 1.9)); k.box(.3, g, -.1, 2.4, g + .3, .5, 'concrete#a8a49a', lm=8)
            for i in range(2): a = .42 + i * .94; bars(k, a, a + .92, g + .32, g + 2.9, -.05, 'pl#aeb6ba', .115, .016, (g + 1.3, g + 1.9)); [k.tube([(a + .46 + r * np.cos(t), g + 1.95 + r * np.sin(t), -.04) for t in np.linspace(0, np.pi, 8)], .012, 'pl#aeb6ba', n=4, caps=False) for r in (.2, .33, .44)]
        # its south side to the alley: two long balconies with level rails and a lozenge in each, doors on them
        with on(k, (14.9, 35.8), (20.85, 34.5)):
            L_ = 6.1
            for y in Y[1:]:
                k.box(-.1, y - .16, 0, L_, y + .02, .98, T_, lm=8); R_ = 'pl#cfd3d2'; [k.tube([(x, y + .02, .9), (x, y + .9, .9)], .022, R_, n=5) for x in (.0, 1.5, 3.0, 4.5, L_ - .08)]; [k.tube([(0, y + h, .9), (L_ - .08, y + h, .9)], .016, R_, n=4) for h in (.18, .42, .66, .9)]; [lozenge(k, x + .5, y + .3, .5, .48, .9, 'pl#dfe2e0', .014) for x in (.0, 1.5, 3.0, 4.5)]; [k.tube([(x, y + h, .05), (x, y + h, .9)], .016, R_, n=4) for x in (0, L_ - .08) for h in (.18, .42, .66, .9)]
                k.box(.5, y + .05, 0, 1.4, y + 2.2, .03, 'pl#dfe2e0', lm=6); pane(k, 2.2, y + .8, 1.5, 1.35, .02, 'pl#e2e4e2', 'gl#4a565c', 2); pane(k, 4.4, y + .8, 1.1, 1.35, .02, 'pl#e2e4e2', 'gl#4a565c', 2)
            bush(k, .0, .3, 1.6, .85, Y[2] + .05, 1.4, 90, 'fine', .45, 431); [k.box(x, Y[2] + .02, .8, x + .07, Y[2] + 2.5, .87, 'mt#5a6064', lm=0) for x in (.0, 3.0, L_ - .1)]; skin(k, [(-.3, Y[2] + 2.5, 1.5), (L_ + .3, Y[2] + 2.5, 1.5), (L_ + .3, Y[2] + 3.4, -3.0), (-.3, Y[2] + 3.4, -3.0)], None, (3, 60, 9), 'tin#5a6468', 6); skin(k, [(-.3, Y[2] + 2.48, 1.5), (L_ + .3, Y[2] + 2.48, 1.5), (L_ + .3, Y[2] + 3.38, -3.0), (-.3, Y[2] + 3.38, -3.0)], None, (3, -60, 9), 'mt#4a5254', 4)
    rg = np.random.default_rng(77)
    for x0, z0, x1, z1, y in ((12, 75.6, 26.4, 86, -2.4), (36.5, 51.5, 48, 60, -1.8), (37.5, 60.5, 48, 71, -4.0), (34.0, 75.2, 47, 86, .8)): dress(k, x0, z0, x1, z1, g, y, rg, 1.4, 'NEW'); k.box(x0, y, z0, x1, y + .3, z1, 'concrete#8f8c84', lm=1)
    # where the street ends: a long cream wall under trees, sky over it (his photograph of February 2011)
    skin(k, [(16, g, 101), (58, g, 97), (58, g + 2.3, 97), (16, g + 2.3, 101)], None, (36, -5, 0), 'stucco#d2c8a6', 2); skin(k, [(-20, g - .02, 98), (90, g - .02, 98), (90, g - .02, 150), (-20, g - .02, 150)], None, (36, 40, 120), 'mt#6a6a58', lm=.5)
    for i, x in enumerate((19, 27, 35, 43, 51)): tree(k, x, 104 + 3 * (i % 2), g, 10.5 + (i * 3 % 4), 4.6, 220, 'broad', 1.9, 150 + i, .2, bare=.35, tint='#c9d2bc')
    
    for q in ((9, 21.75, 20.95, 34.5, 5), (9, 34.5, 17.5, 36.0, 5), (20.2, 21.9, 21.95, 30.2, 1.2)): k.solid((q[0], g, q[1]), (q[2], g + q[4], q[3]))
def vanbao(k):
    from vb2 import vb2; north(k); lane49(k); grocer(k); vb2(k)
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); k.step = 1.4; r = []
    for f in (north, lane49, grocer): f(k); r.append((f.__name__, sum(len(t) for t in k.T)))
    m = k.done(); print(len(m['T']), 'triangles', r, [n for n in m['mats'] if n.split('#')[0] not in M][:9])
