"""What stands round the school and shows from its windows and its yard: the neighbour school to the north, the houses across Cửa Bắc and behind the east house, the citadel's trees to the south. Fronts drawn (facs), not anybody's"""
from sk import *; from nhaa import pic, frame, slope, X0, X1, ZN; import json, os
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
        W = x1 - x0; n = 12; w = W / n; poly(k, rect(0, 0, W, H), [], 'yel#f7e3a0', 0, lm=7)
        for i in range(n + 1): k.box(max(0, i * w - .2), 0, 0, min(W, i * w + .2), H, .14, 'yel#f0c860', skip='z', lm=5)
        for y in (3.9, 7.6, 11.3): k.box(0, y, 0, W, y + .18, .10, 'yel#f0c860', skip='z', lm=4)
        r = np.random.default_rng(3)
        for i in range(n):
            for f, y in enumerate((1.1, 4.75, 8.45, 12.1)):
                q = (i + .5) * w; h = 1.9; k.box(q - .75, y - .14, 0, q + .75, y - .03, .14, 'yel#f0c860', skip='z', lm=0)
                if r.random() < .55: [pic(k, q - .7 + j * .35, y, q - .7 + (j + 1) * .35, y + h, 'dlouv', .05, 0) for j in range(4)]
                else: pic(k, q - .55, y, q, y + h, 'bwin', .02, 0); pic(k, q, y, q + .55, y + h, 'bwin', .02, 0); [pic(k, a, y, a + .5, y + h, 'dlouv', .06, 0) for a in (q - 1.06, q + .56)]; [k.box(q - .55 + j * .14, y, .07, q - .53 + j * .14, y + h, .09, 'mt#d9cda8', lm=0) for j in range(9)]
                if r.random() < .28:
                    with k.at(q + (.9 if r.random() < .5 else -.9), y - .95, .02): from things_out import acbox; acbox(k)
        k.solid((0, 0, -.2), (W, 3, .2))
    k.box(x0, 0, z - 12, x1, H, z, 'gflat#e0c070', skip='yZ', lm=1.5); slope(k, [(x0 - .5, H, z + .7), (x1 + .5, H, z + .7), (x1 + .5, H + 3, z - 6), (x0 - .5, H + 3, z - 6)], 'roofA', 2); k.box(-7.2, 0, -14.75, 95, 2.6, -14.55, 'oldyel', skip='y', lm=4)
def houses(k):
    r = np.random.default_rng(7); z = -30.
    while z < 128:                                                       # across Cửa Bắc
        w = r.uniform(3.6, 5.6); h = (6.8, 10., 13.4, 13.4, 16.6)[int(r.integers(5))]; house(k, -21.6, z + w / 2, 90, w, h, 14, int(r.integers(FN))); z += w + (0 if r.random() < .9 else 2.4)
    z = -14.
    while z < 104:                                                       # behind the east house
        w = r.uniform(3.8, 6.); h = (6.8, 10., 13.4)[int(r.integers(3))]; house(k, 88.5 + r.uniform(0, 2), z + w / 2, -90, w, h, 11, int(r.integers(FN))); z += w
    for x in np.arange(52, 92, 5.): house(k, x + 2.4, -19 - r.uniform(0, 2), 0, 4.8, (6.8, 10., 13.4)[int(r.integers(3))], 9, int(r.integers(FN)))
    for x in np.arange(-60, -26, 5.): house(k, x, -34, 0, 5, 13.4, 9, int(r.integers(FN)))
def street(k):
    """Cửa Bắc itself, a strip of it: pavement, kerb, asphalt"""
    k.panel((-10.0, -.14, 128), (1, 0, 0), (0, 0, -1), 2.9, 170, 'pave', lm=3) if False else k.panel((-12.0, .0, 128), (1, 0, 0), (0, 0, -1), 4.8, 170, 'pave', lm=4); k.box(-12.15, -.14, -42, -12.0, .0, 128, 'kerb', skip='yzZ', lm=3); k.panel((-19.0, -.14, 128), (1, 0, 0), (0, 0, -1), 6.9, 170, 'asph', lm=3); k.box(-19.15, -.14, -42, -19.0, 0, 128, 'kerb', skip='yzZ', lm=2); k.panel((-21.6, 0, 128), (1, 0, 0), (0, 0, -1), 2.5, 170, 'pave', lm=3)
def south(k):
    """toward Phan Đình Phùng: bare ground, the trees of the pavement, over them the citadel's"""
    import yard; k.panel((-7.2, -.02, 122.), (1, 0, 0), (0, 0, -1), 102, 58, 'earth', lm=3); r = np.random.default_rng(12); P, N = [], []; import plants
    for i in range(26):                                                  # a far bank of leaves
        x = -60 + i * 7.4 + r.uniform(-2, 2); z = r.uniform(134, 150); h = r.uniform(13, 20); k.tube([(x, 0, z), (x + r.uniform(-1, 1), h * .5, z)], .35, 'bark', n=5, caps=False); p, d = plants.blob(r, 54, (x, h * .72, z), (5.8, h * .30, 5.)); P.append(p); N.append(d)
    plants.cards(k, np.concatenate(P), np.concatenate(N), 3.2, 'broad', r, '#dfe6cf')
