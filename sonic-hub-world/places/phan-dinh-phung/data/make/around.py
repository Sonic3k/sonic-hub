"""What stands round the school and shows from its windows and its yard: the neighbour school to the north, the houses across Cửa Bắc and behind the east house, the citadel's trees to the south. Fronts drawn (facs), not anybody's"""
from sk import *; from nhaa import pic, frame, slope, X0, X1, ZN; import json, os, math
FN = 10; FW = 4.2
def house(k, x, z, ry, w, h, d, i, lm=3, side='gflat'):
    """a tube house: its front a picture (number i), its sides plain; x, z: the middle of its front, which looks along +z turned by ry"""
    with k.at(x, 0, z, ry=ry): u0 = (i % FN) / FN + .004; u1 = (i % FN + 1) / FN - .004; k.quad((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, h, 0), (-w / 2, h, 0), 'fac', [(u0, 0), (u1, 0), (u1, min(1, h / 17.)), (u0, min(1, h / 17.))], lm); c = ('#d8cdb0', '#c9c3b4', '#d2b98a', '#b9b2a2', '#cfc9bc', '#c4a878')[i % 6]; k.box(-w / 2, 0, -d, w / 2, h, 0, side + c, skip='yZ', lm=1.5); (i % 3 == 0) and slope(k, [(-w / 2 - .1, h + 2.2, .1), (w / 2 + .1, h + 2.2, .1), (w / 2 + .1, h + 2.9, -d * .7), (-w / 2 - .1, h + 2.9, -d * .7)], ('roofsheet', 'roofgreen', 'tin#8a9aa4')[i // 3 % 3], 1.5, True)
    if i % 3 == 0:                                                       # the room on the roof under that sheet, two pipes before it
        with k.at(x, 0, z, ry=ry): k.box(-w / 2 + .08, h, -d * .7, w / 2 - .08, h + 2.44, -d * .3, side + c, skip='y', lm=1.5); [k.box(q - .04, h, -.1, q + .04, h + 2.2, -.02, 'mt#7d8488', skip='yY', lm=0) for q in (-w / 2 + .1, w / 2 - .1)]
def next_school(k):
    """the neighbour, seventeen metres of yellow wall across a narrow yard: brown shutters, bars, boxes of air conditioners"""
    x0, x1, z, H = -2.9, 47.3, -18.4, 14.6
    with k.at(x0, 0, z):
        W = x1 - x0; n = 12; w = W / n; poly(k, rect(0, 0, W, H), [], 'yel#dfcb92', 0, lm=7)
        for i in range(n + 1): k.box(max(0, i * w - .2), 0, 0, min(W, i * w + .2), H, .14, 'yel#d9b45c', skip='z', lm=5)
        for y in (3.9, 7.6, 11.3): k.box(0, y, 0, W, y + .18, .10, 'yel#d9b45c', skip='z', lm=4)
        r = np.random.default_rng(3)
        for i in range(n):
            for f, y in enumerate((1.1, 4.75, 8.45, 12.1)):
                q = (i + .5) * w; h = 1.9; k.box(q - .75, y - .14, 0, q + .75, y - .03, .14, 'yel#d9b45c', skip='z', lm=0)
                if r.random() < .55: [pic(k, q - .7 + j * .35, y, q - .7 + (j + 1) * .35, y + h, 'dlouv', .05, 0) for j in range(4)]
                else: pic(k, q - .55, y, q, y + h, 'bwin', .02, 0); pic(k, q, y, q + .55, y + h, 'bwin', .02, 0); [pic(k, a, y, a + .5, y + h, 'dlouv', .06, 0) for a in (q - 1.06, q + .56)]; [k.box(q - .55 + j * .14, y, .07, q - .53 + j * .14, y + h, .09, 'mt#d9cda8', lm=0) for j in range(9)]
                if r.random() < .28:
                    with k.at(q + (.9 if r.random() < .5 else -.9), y - .95, .02): from things_out import acbox; acbox(k)
        k.solid((0, 0, -.2), (W, 3, .2))
    k.box(x0, 0, z - 12, x1, H, z, 'gflat#e0c070', skip='yZ', lm=1.5); slope(k, [(x0 - .5, H, z + .7), (x1 + .5, H, z + .7), (x1 + .5, H + 3, z - 6), (x0 - .5, H + 3, z - 6)], 'roofA', 2); k.box(-7.2, 0, -14.75, 95, 2.6, -14.55, 'oldyel', skip='y', lm=4)
AC = dict(old=(0, 8., 9.4), corner=(384, 10.5, 15.3), perg=(888, 6., 14.6), beige=(1176, 5.2, 15.4), white=(1426, 5.6, 13.6), tower=(1695, 5.6, 20.))   # stex3.py, across: where each front begins, its width and height
def over(k):
    """over the way on Cửa Bắc, what the photographs show of it above the row's roof (5/9/2007) and out of the window by the stairs (19/5/2008): an old yellow house under tiles with green shutters, a tall cream one with round windows down its corner, a white round tower with a green cap, houses with balconies and a room under red sheet on the roof. Between and beyond them it is a guess, and so is every word on their boards"""
    def front(n, z, side, d=11., w=None):
        p, W, H = AC[n]; w = w or W; u0, u1 = (p + 1.5) / 2048, (p + W * 48 - 1.5) / 2048
        with k.at(-21.6, 0, z + w / 2, ry=90): k.quad((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, H, 0), (-w / 2, H, 0), 'across', [(u0, 0), (u1, 0), (u1, H * 48 / 1024), (u0, H * 48 / 1024)], 5); k.box(-w / 2, 0, -d, w / 2, H, 0, 'gflat' + side, skip='yZ', lm=1.5)
        return z, z + w, H
    slab = lambda z0, z1, y, d=.8, c='white#e9e5d8', t=.12: k.box(-21.6, y, z0, -21.6 + d, y + t, z1, c, skip='x', lm=0)
    def rail(z0, z1, y, d=.8, h=.92, c='white#f1eee4', step=.2): slab(z0, z1, y, d); x = -21.6 + d; k.box(x - .10, y + h, z0, x, y + h + .08, z1, c, lm=0); [k.box(x - .08, y + .1, z, x - .02, y + h, z + .07, c, skip='yY', lm=0) for z in np.arange(z0 + .05, z1 - .06, step)]
    # an old one, two storeys under tiles
    z0, z1, H = front('old', -12.5, '#d8b058', 8.); xe, xr = -21.1, -25.6; yr = 11.3; [slope(k, P, 'roofold', 4) for P in ([(xe, H - .1, z1 + .3), (xe, H - .1, z0 - .3), (xr, yr, z0 + .5), (xr, yr, z1 - .5)], [(-30.1, H - .1, z0 - .3), (-30.1, H - .1, z1 + .3), (xr, yr, z1 - .5), (xr, yr, z0 + .5)], [(-30.1, H - .1, z1 + .3), (xe, H - .1, z1 + .3), (xr, yr, z1 - .5)], [(xe, H - .1, z0 - .3), (-30.1, H - .1, z0 - .3), (xr, yr, z0 + .5)])]
    slab(z0 + .1, z1 - .1, 4.42, .9, 'oldyel'); k.box(-20.86, 4.5, z0 + .1, -20.72, 5.5, z1 - .1, 'yel#c9a04e', skip='y', lm=0) if False else [k.box(-20.84, 4.54, z, -20.72, 5.34, z + .13, 'yel#d8b868', skip='yY', lm=0) for z in np.arange(z0 + .15, z1 - .2, .26)]; k.box(-20.88, 5.34, z0 + .1, -20.68, 5.46, z1 - .1, 'yel#cfae60', lm=0)
    for z, c, h in ((z0 + 1.1, '3f7a4a', .5), (z0 + 2.0, '57924f', .7), (z0 + 5.6, '4a8a48', .55), (z0 + 6.6, '6a9a4a', .4)): k.cyl((-20.95, 4.55, z), (-20.95, 4.8, z), .11, 'mt#9a5a3c', n=8); k.ball(-20.95, 4.98 + h * .3, z, h * .42, 'mt#' + c, 7, 5)
    for z, w, h, y in ((z0 + .5, 3.0, 2.6, 13.9), (z0 + 4.4, 3.2, 2.2, 14.8)): k.box(-36, H, z, -29.5, y, z + w, 'gflat#d9d5c8', skip='yx', lm=2); slope(k, [(-29.0, y, z + w + .3), (-29.0, y, z - .3), (-32.5, y + .8, z - .3), (-32.5, y + .8, z + w + .3)], 'roofsheet' if h > 2.4 else 'tin#5f97a6', 2)      # what stood higher behind it: a red sheet roof, a blue one
    # two narrow ones, white and beige
    z0, z1, H = front('white', -4.5, '#dedbd0'); slope(k, [(-21.4, H + 2.0, z1), (-21.4, H + 2.0, z0), (-28, H + 2.7, z0), (-28, H + 2.7, z1)], 'roofsheet', 2, True); k.box(-28, H, z0 + .1, -23.4, H + 2.1, z1 - .1, 'gflat#d2cfc4', skip='y', lm=2); [k.box(-21.7, H, z, -21.6, H + 2.0, z + .1, 'mt#7d8488', skip='yY', lm=0) for z in (z0 + .1, (z0 + z1) / 2, z1 - .2)]
    z0, z1, H = front('beige', 1.1, '#d6c79c'); [rail(z0 + .2, z1 - .2, y - .14, .75, .98, 'mt#5d6b6a', .16) for y in (4.3, 7.8, 11.3)]; k.box(-27, H, z0 + .3, -23, H + 2.4, z1 - .3, 'gflat#cdbf96', skip='y', lm=2); k.box(-27.3, H + 2.4, z0 + .1, -22.2, H + 2.55, z1 - .1, 'grey', lm=0)
    # the cream one: red tiled gables, balconies, round windows down its north corner
    z0, z1, H = front('corner', 7.8, '#e4d8b4', 13.); m = z0 + 6.6
    for a, b, h in ((z0 + .1, m, 2.1), (m + .5, z1 - .1, 1.5)):
        c = (a + b) / 2; k.add(np.array([(-21.6, H, b), (-21.6, H, a), (-21.6, H + h, c)]), np.tile([1., 0, 0], (3, 1)), np.array([(0, 0), (b - a, 0), ((b - a) / 2, h)]), [[0, 1, 2]], 'white#ece2c2', np.array([(0, 0), (b - a, 0), ((b - a) / 2, h)]), 3); [slope(k, P, 'roofred#e0b0a0', 3) for P in ([(-34, H - .1, a - .35), (-21.2, H - .1, a - .35), (-21.2, H + h + .05, c), (-34, H + h + .05, c)], [(-21.2, H - .1, b + .35), (-34, H - .1, b + .35), (-34, H + h + .05, c), (-21.2, H + h + .05, c)])]
    [rail(z1 - 7.1 - .1, z1 - 3.1, y - .47, .8) for y in (4.6, 8.2, 11.8)]; k.box(-21.6, 15.1, z0 - .1, -21.2, 15.3, z1 + .1, 'white#e6dbb8', lm=0)
    [k.cyl((-21.62, y + 1.0, z1 - 9.3), (-21.52, y + 1.0, z1 - 9.3), .56, 'mt#2f8f8c', n=18) for y in (4.6, 8.2, 11.8) if False]
    # the white tower: rails round every floor, a green cap
    p, W, H = AC['tower']; cx, cz, R = -24.2, 22.0, 2.6; n = 15; a = np.linspace(-np.pi / 2, np.pi / 2, n); H = 17.4; P = [[(cx + R * math.cos(q), y, cz - R * math.sin(q)) for q in a] for y in (0, H)]; u = (p + 2 + (W * 48 - 4) * (a / np.pi + .5)) / 2048; k.net(np.array(P), 'across', uv=np.array([[(e, y * 48 / 1024) for e in u] for y in (0, H)]), lm=4); k.box(-31, 0, cz - R, cx, H, cz + R, 'gflat#dedcd4', skip='yX', lm=2)
    for y in (3.85, 7.15, 10.45, 13.75, 17.2):
        with k.at(cx, y, cz): k.lathe([(R, 0), (R + .42, .02), (R + .42, .14), (R, .16)], 'white#f0eee6', 24, sharp=(1, 2)); k.lathe([(R + .34, .82), (R + .42, .82), (R + .42, .92), (R + .34, .92)], 'white#f3f1ea', 24, sharp=(0, 1, 2, 3)); [k.box(-.03, .1, -.03, .03, .84, .03, 'white#efede4', skip='yY', lm=0) if False else k.cyl(((R + .38) * math.cos(q), .12, (R + .38) * math.sin(q)), ((R + .38) * math.cos(q), .84, (R + .38) * math.sin(q)), .035, 'white#efede4', n=4, caps=False) for q in np.linspace(-1.75, 1.75, 30)]
    with k.at(cx, 17.35, cz): k.lathe([(1.75, 0), (1.75, 2.3), (2.15, 2.35), (2.15, 2.55), (1.8, 2.6)], 'white#f0eee6', 20, sharp=(1, 2, 3)); k.lathe([(1.85, 2.58), (1.72, 3.2), (1.3, 3.85), (.7, 4.25), (.18, 4.42), (.10, 4.9), (1e-3, 5.0)], 'mt#4f8a78', 20); [k.box(1.72 * math.cos(q) - .03, .5, 1.72 * math.sin(q) - .3, 1.72 * math.cos(q) + .06, 1.9, 1.72 * math.sin(q) + .3, 'mt#4f5c62', lm=0) for q in (0, .62, -.62)]
    # a house with a room under brown-red tiles on its roof behind a white rail
    z0, z1, H = front('perg', 44., '#e2d6b6'); [rail(z0 + .3, z1 - .3, y - .14, .75) for y in (4.2, 7.5, 10.9)]; rail(z0, z1, H - .12, .3, .95); y = H + 2.7; k.box(-28, H, z0 + .8, -23.6, y, z1 - .8, 'gflat#e8dfc6', skip='y', lm=2); [k.box(-22.1, H, z, -21.9, y, z + .2, 'white#efeade', skip='yY', lm=0) for z in (z0 + .5, z1 - .7)]; c = (z0 + z1) / 2
    [slope(k, P, 'roofred#c89a8c', 3) for P in ([(-21.4, y, z1 + .1), (-21.4, y, z0 - .1), (-23.6, y + 1.5, c - .4), (-23.6, y + 1.5, c + .4)], [(-21.4, y, z0 - .1), (-28.4, y, z0 - .1), (-26.2, y + 1.5, c - .4), (-23.6, y + 1.5, c - .4)], [(-28.4, y, z1 + .1), (-21.4, y, z1 + .1), (-23.6, y + 1.5, c + .4), (-26.2, y + 1.5, c + .4)])]; k.box(-28.4, y - .1, z0 - .1, -21.4, y, z1 + .1, 'white#e9e3d2', lm=0)
    # beige ones to the south of it
    for z, n in ((50.2, 'beige'), (55.5, 'white'), (61.2, 'beige')):
        a, b, H = front(n, z, '#d8cba6'); n == 'beige' and [rail(a + .2, b - .2, y - .14, .75, .98, 'mt#6d7a78', .16) for y in (4.3, 7.8, 11.3)]; k.box(-27, H, a + .4, -23.4, H + 2.2, b - .4, 'gflat#d9cda8', skip='y', lm=2); slope(k, [(-21.7, H + 2.2, b), (-21.7, H + 2.2, a), (-27.4, H + 2.9, a), (-27.4, H + 2.9, b)], 'roofgreen' if n == 'beige' else 'tin#8a9aa4', 2, True)
    from things_out import tankup
    for x, y, z in ((-25, 15.95, 3.7), (-26, 15.5, 16.5), (-25.5, 14.7, 46.8)):
        with k.at(x, y + (2.2 if z == 3.7 else 0), z): tankup(k, .5, 1.2, .7)
def houses(k):
    r = np.random.default_rng(7); over(k)
    for z, z1 in ((-30., -12.5), (24.9, 44.), (66.4, 128)):              # across Cửa Bắc, between those
        while z < z1 - 2.4:
            w = min(r.uniform(3.6, 5.6), z1 - z); w = z1 - z if z1 - z - w < 2.4 else w; h = (6.8, 10., 13.4, 13.4, 16.6)[int(r.integers(5))]; house(k, -21.6, z + w / 2, 90, w, h, 14, int(r.integers(FN))); z += w
    z = -14.
    while z < 104:                                                       # behind the east house
        w = r.uniform(3.8, 6.); h = (6.8, 10., 13.4)[int(r.integers(3))]; house(k, 88.5 + r.uniform(0, 2), z + w / 2, -90, w, h, 11, int(r.integers(FN))); z += w
    for x in np.arange(52, 92, 5.): house(k, x + 2.4, -19 - r.uniform(0, 2), 0, 4.8, (6.8, 10., 13.4)[int(r.integers(3))], 9, int(r.integers(FN)))
    for x in np.arange(-60, -26, 5.): house(k, x, -34, 0, 5, 13.4, 9, int(r.integers(FN)))
def street(k):
    """Cửa Bắc itself, a strip of it: pavement, kerb, asphalt"""
    k.panel((-10.0, -.14, 128), (1, 0, 0), (0, 0, -1), 2.9, 170, 'pave', lm=3) if False else k.panel((-12.0, -.004, 128), (1, 0, 0), (0, 0, -1), 4.8, 170, 'pave', lm=4); k.box(-12.15, -.14, -42, -12.0, .0, 128, 'kerb', skip='yzZ', lm=3); k.panel((-19.0, -.14, 128), (1, 0, 0), (0, 0, -1), 6.9, 170, 'asph', lm=3); k.box(-19.15, -.14, -42, -19.0, 0, 128, 'kerb', skip='yzZ', lm=2); k.panel((-21.6, 0, 128), (1, 0, 0), (0, 0, -1), 2.5, 170, 'pave', lm=3)
def south(k):
    """toward Phan Đình Phùng: bare ground, the road beyond the wall, on its far side the citadel's yellow wall with rails on it and a bank of old trees behind"""
    import leafy; k.panel((-7.2, -.03, 112.), (1, 0, 0), (0, 0, -1), 102, 48, 'earth', lm=3); r = np.random.default_rng(12); C = []
    k.panel((-60, -.02, 115.6), (1, 0, 0), (0, 0, -1), 190, 5.0, 'pave', lm=1.5); k.panel((-60, -.14, 126.4), (1, 0, 0), (0, 0, -1), 190, 10.8, 'asph', lm=1.2); k.panel((-60, -.02, 131.6), (1, 0, 0), (0, 0, -1), 190, 5.2, 'pave', lm=1.2); [k.box(-60, -.14, z, 130, -.01, z + .16, 'kerb', skip='yxX', lm=1) for z in (115.5, 126.3)]
    k.box(-60, 0, 131.6, 130, 1.5, 131.8, 'oldyel', skip='yxXZ', lm=2); k.box(-60, 1.5, 131.55, 130, 1.6, 131.85, 'grey', skip='xXZ', lm=0)
    for x in np.arange(-58, 128, 3.2): k.box(x - .16, 0, 131.5, x + .16, 2.7, 131.9, 'oldyel', skip='yZ', lm=1); [k.box(x + .42 + j * .60, 1.6, 131.68, x + .455 + j * .60, 2.5, 131.70, 'mt#3a3d3c', skip='yYZ', lm=0) for j in range(5)] if -20 < x < 96 else None; k.box(x + .16, 2.36, 131.67, x + 3.04, 2.40, 131.71, 'mt#3a3d3c', skip='xXZ', lm=0)
    L = leafy.Leaves(r)
    for i in range(30):                                                  # a far bank of leaves, each crown on its trunk
        x = -62 + i * 6.6 + r.uniform(-2, 2); z = r.uniform(135, 150); h = r.uniform(13, 20); t = np.array([x + r.uniform(-.8, .8), h * .42, z]); k.tube([(x, 0, z), tuple((np.array([x, 0, z]) + t) / 2 + r.normal(0, .2, 3) * [1, 0, 1]), tuple(t)], [.42, .34, .28], 'bark', n=6, caps=False); g = np.array([.80, .86, .80]) * r.uniform(.82, 1.08)
        for j in range(5): a = j * 1.257 + r.uniform(-.4, .4); e = t + [math.cos(a) * r.uniform(2.4, 4.4), h * r.uniform(.16, .40), math.sin(a) * r.uniform(2., 3.4)]; k.tube([tuple(t - [0, .3, 0]), tuple((t + e) / 2 + [0, .5, 0]), tuple(e)], [.17, .11, .05], 'bark', n=4, caps=False); C.append((e, r.uniform(1.9, 2.8)))
        for c, q in C[-5:] + [(t + [0, h * .34, 0], 3.4)]:                 # round every limb's end, and one on top: a clump
            for _ in range(int(q * 8)): v = nrm(r.normal(0, 1, 3)) * r.uniform(.35, 1.) ** .6; L.card(c + v * [q, q * .72, q], v + [0, .4, 0] + r.normal(0, .35, 3), r.normal(0, 1, 3), leafy.METRES['khayac'] * r.uniform(1.15, 1.6), 'khayac', leafy.green(r, g * (.82 + .26 * max(0, v[1]))), .12)
    L.put(k)
