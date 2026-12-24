"""python3 pics_flora.py : the plants of the street of flowers (flower_street.py), cut out and drawn here one beside the other on a single sheet, t_flora (CELL says where each is), and the ground they stood on: white pebbles, pink
gravel, a bed of small chrysanthemums. Which plants there were and their colours: his own pictures of 1 January 2010; no picture went into these"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_square import *
import cv2; S = 256; W, H = 5, 6
CELL = {n: c for n, c in (('tulip_r', (0, 0, 1, 1)), ('tulip_p', (1, 0, 1, 1)), ('tulip_y', (2, 0, 1, 1)), ('lily_r', (3, 0, 1, 1)), ('lily_m', (4, 0, 1, 1)), ('poin_r', (0, 1, 1, 1)), ('poin_c', (1, 1, 1, 1)), ('brom', (2, 1, 1, 1)), ('claw', (3, 1, 1, 1)), ('rice', (4, 1, 1, 1)),
        ('reed', (0, 2, 1, 2)), ('bamboo', (1, 2, 1, 2)), ('areca', (2, 2, 2, 1)), ('calla', (4, 2, 1, 1)), ('moth', (2, 3, 1, 1)), ('spike', (3, 3, 1, 1)), ('cactus', (4, 3, 1, 1)), ('broad', (0, 4, 1, 1)), ('azalea', (1, 4, 1, 1)), ('cab_w', (2, 4, 1, 1)), ('cab_v', (3, 4, 1, 1)), ('peach', (4, 4, 1, 1)), ('quat', (0, 5, 1, 1)), ('mossy', (1, 5, 1, 1)), ('lotus', (2, 5, 1, 1)))}
UV = {n: (x / W + .003, 1 - (y + h) / H + .003, (x + w) / W - .003, 1 - y / H - .003) for n, (x, y, w, h) in CELL.items()}
def leaf(c, x, y, a, l, w, col, bend=0., k=.42):
    """a pointed leaf from (x, y) the way a (0: up, clockwise), l long, w broad at k of its length, bent aside"""
    c.save(); c.translate(x, y); c.rotate(a); c.move_to(0, 0); c.curve_to(-w * .5, -l * k * .5, -w * .55 + bend * .4, -l * k * 1.3, bend, -l); c.curve_to(w * .55 + bend * .4, -l * k * 1.3, w * .5, -l * k * .5, 0, 0); c.set_source_rgb(*hx(col)); c.fill()
    c.move_to(0, 0); c.curve_to(0, -l * .4, bend * .5, -l * .7, bend, -l); c.set_source_rgba(1, 1, 1, .14); c.set_line_width(max(.7, w * .08)); c.stroke(); c.restore()
def stem(c, P, w, col): c.move_to(*P[0]); (c.curve_to(*P[1], *P[2], *P[3]) if len(P) == 4 else [c.line_to(*p) for p in P[1:]]); c.set_source_rgb(*hx(col)); c.set_line_width(w); c.set_line_cap(1); c.stroke()
def blob(c, x, y, rx, ry, col, a=1., t=0.): c.save(); c.translate(x, y); c.rotate(t); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*hx(col), a); c.fill()
def star(c, x, y, r, n, col, w=.42, a0=0., mid=None, squash=1., cols=None):
    """n pointed petals about a middle"""
    for i in range(n):
        c.save(); c.translate(x, y); c.scale(1, squash); leaf(c, 0, 0, a0 + i * 6.283 / n, r, r * w, (cols or [col])[i % len(cols or [col])]); c.restore()
    if mid: blob(c, x, y, r * .16, r * .16 * squash, mid)
G1 = ('2f6a34', '3c7d3a', '4b8f42', '27592e'); pick = lambda q, L: L[int(q.integers(len(L)))]
def tulips(c, q, cols):
    for i in range(46): leaf(c, q.uniform(2, 254), 257, q.uniform(-.34, .34), q.uniform(90, 175), q.uniform(11, 20), pick(q, ('4f8f5a', '3f7f4c', '5fa066', '35703f')), q.uniform(-10, 10))
    for i in range(30):
        x, y = 8 + 240 * ((i * .618) % 1), q.uniform(26, 92) + (i % 3) * 8; stem(c, [(x + q.uniform(-5, 5), 256), (x, y + 10)], 3.2, '6aa65c'); k = pick(q, cols); r = q.uniform(8.5, 11.5)
        blob(c, x, y, r, r * 1.32, k); c.save(); c.translate(x, y); [leaf(c, d * r * .55, r * 1.2, d * .12, r * 2.7, r * 1.15, k) for d in (-1, 1, 0)]; c.restore(); blob(c, x - r * .3, y - r * .2, r * .22, r * .7, 'ffffff', .28)
def lilies(c, q, cols, open_=False):
    for i in range(20):
        x, y = 7 + 242 * ((i * .618) % 1), q.uniform(48, 104) + (i % 3) * 7 - (22 if open_ else 0); stem(c, [(x, 256), (x + q.uniform(-4, 4), y)], 2.6, '5a8a48')
        for k in range(17): u = k / 17; Y = 256 - (256 - y) * (u * .94 + .04); d = 1 if k % 2 else -1; leaf(c, x, Y, d * q.uniform(.75, 1.25), q.uniform(20, 33) * (1.1 - .4 * u), 6.5, pick(q, ('3f8040', '4f9248', '32703a', '62a452')), d * 4)
        k = pick(q, cols)
        if open_ and i % 4: star(c, x, y, q.uniform(17, 24), 6, k, .46, q.uniform(0, 1), 'e8d890', q.uniform(.6, .95))
        else: [leaf(c, x, y + 6, t + q.uniform(-.1, .1), q.uniform(17, 26), 8.5, k) for t in (-.42, 0, .42)]
def poinsettia(c, q, cols):
    leaf_ = ('2f6b35', '27592d', '3b7a3c'); [leaf(c, 128 + q.uniform(-40, 40), 236, q.uniform(-1.5, 1.5), q.uniform(60, 118), 34, pick(q, leaf_)) for i in range(26)]; c.move_to(88, 206); c.line_to(168, 206); c.line_to(158, 256); c.line_to(98, 256); c.close_path(); c.set_source_rgb(*hx('8a4a34')); c.fill()
    [leaf(c, 128 + q.uniform(-64, 64), q.uniform(120, 200), q.uniform(-1.9, 1.9), q.uniform(40, 62), 27, pick(q, leaf_)) for i in range(30)]
    for x, y, r in ((62, 128, 52), (194, 124, 53), (128, 142, 55), (96, 78, 52), (164, 74, 52), (36, 168, 40), (220, 168, 40), (130, 42, 40)): star(c, x, y, r, 7, None, .50, q.uniform(0, 1), None, .84, cols[:3]); star(c, x, y - 3, r * .62, 6, None, .52, q.uniform(0, 1), 'e0c23a', .84, cols[1:])
def bromeliad(c, q):
    for i in range(30): d = q.uniform(-1.62, 1.62); leaf(c, 128 + d * 5, 252, d, q.uniform(98, 142) * (1 - .16 * abs(d)), 15, pick(q, ('2c6636', '3a7a40', '225228', '4a8c4a')), d * 26, .3)
    stem(c, [(128, 250), (128, 110)], 7, '5a7a3a')
    for i in range(24): u = i / 24; d = 1 if i % 2 else -1; leaf(c, 128, 172 - 128 * u, d * (1.02 - .82 * u), 46 * (1 - .38 * u), 13, pick(q, ('e0301c', 'f0481e', 'c8201a', 'f46a24')), d * 5)
    leaf(c, 128, 46, 0, 40, 11, 'f4602a')
def claws(c, q):
    """heliconias: beaks one over the other up a stalk"""
    for i in range(15):
        x0, x, y = 128 + q.uniform(-52, 52), 12 + 232 * ((i * .618) % 1), q.uniform(14, 92); stem(c, [(x0, 256), (x0 + (x - x0) * .25, 190), (x0 + (x - x0) * .7, y + 70), (x, y + 32)], 4, pick(q, ('7a8f3e', '8a9a4a', '66803a'))); t = (x - x0) / 260
        for k in range(5): d = 1 if (k + i) % 2 else -1; leaf(c, x + t * -9 * k, y + 32 - 9 * k * .4 + k * 9, d * q.uniform(.75, 1.15) + t, q.uniform(27, 39), 9.5, pick(q, ('e02818', 'f0401c', 'c81c14', 'f45a30')), d * -5)
        leaf(c, x, y + 30, t * 1.4, 32, 8, 'f04a20')
def rice(c, q):
    for i in range(150): x, a, l = q.uniform(0, 256), q.uniform(-.30, .30), q.uniform(130, 225); k = pick(q, ('c8a04a', 'd8b45e', 'b08a3a', 'e2c67a', '9a7a34')); b = q.uniform(-36, 36); stem(c, [(x, 257), (x + a * 60, 256 - l * .5), (x + a * l * .8, 256 - l * .85), (x + a * l + b, 256 - l + abs(b) * .5)], q.uniform(1.4, 2.6), k)
    for i in range(60): x, y = q.uniform(4, 252), q.uniform(26, 110); b = q.uniform(-20, 20); [blob(c, x + b * t, y + 20 * t * t, 2.8, 4.2, pick(q, ('e6c878', 'd4ac50')), 1, b * .03) for t in np.linspace(0, 1, 6)]
def reeds(c, q):
    for i in range(70): x, l = q.uniform(2, 254), q.uniform(360, 500); a = q.uniform(-26, 26); stem(c, [(x, 514), (x + a * .2, 380), (x + a * .5, 240), (x + a, 512 - l + 40)], q.uniform(1.8, 3.4), pick(q, ('8a7a48', 'a08c58', '6e6a3e', 'b09a68', '7c6a44')))
    for i in range(80): x, y = q.uniform(0, 256), q.uniform(150, 470); leaf(c, x, y, q.uniform(-.7, .7), q.uniform(70, 130), 5, pick(q, ('9a8a54', '7f7a48', 'b8a470')), q.uniform(-24, 24))
    for i in range(46):
        x, y, a = q.uniform(8, 248), q.uniform(40, 190), q.uniform(-.38, .38); k = pick(q, ('9a7f6a', 'b09880', '86705e', 'c2ab92', '7a6250'))
        for j in range(26): u = j / 26; X, Y = x + np.sin(a) * 86 * (u - .5), y - np.cos(a) * 86 * (u - .5); d = 1 if j % 2 else -1; leaf(c, X, Y, a + d * .42, 26 * (1.1 - u * .7), 4.6, k, d * 3)
def bamboo(c, q):
    for i in range(6):
        x = 22 + i * 42 + q.uniform(-10, 10); a = q.uniform(-22, 22); k = pick(q, ('7f9a48', '93a856', '6b863c', 'a8a45e')); w = q.uniform(5.5, 9); stem(c, [(x, 516), (x + a * .3, 360), (x + a * .7, 180), (x + a * 1.4, -4)], w, k)
        for y in range(40, 512, 47): u = 1 - y / 512; X = x + a * 1.4 * u ** 1.15; rect(c, X - w * .62, y, w * 1.24, 2.6, 'd8d4a0' if i % 2 else '4c6030')
    for i in range(125):
        x, y = q.uniform(6, 250), q.uniform(6, 420) ** 1.0; d = 1 if q.random() < .5 else -1; stem(c, [(x - d * 26, y - 6), (x, y)], 1.4, '7a8a48')
        for j in range(6): leaf(c, x - d * j * 5, y - j * 1.5, d * q.uniform(1.2, 2.5), q.uniform(24, 44), 6.4, pick(q, ('6fa04a', '86b458', '5a8a3e', '9cc268', 'c4b888', 'b0a070') if i % 5 else ('c8b48a', 'b89c70', 'd8c8a0')), d * 5)
def areca(c, q):
    for i, a in enumerate(np.linspace(-1.5, 1.5, 11)[[0, 10, 1, 9, 2, 8, 3, 7, 4, 6, 5]]):
        l = 232 - 40 * (1 - abs(a) / 1.5); P = [(256 + np.sin(a * u) * l * u * 1.05, 252 - np.cos(a * u * .9) * l * u * (1.02 - .32 * u * abs(a) / 1.5) + 66 * u * u * abs(a) / 1.5) for u in np.linspace(0, 1, 34)]; k = ('356f34', '44823e', '2b5f2c', '559446')
        for j in range(3, 34): u = j / 33; d_ = np.arctan2(P[j][0] - P[j - 1][0], P[j - 1][1] - P[j][1]); [leaf(c, *P[j], d_ + s * (.95 - .35 * u) + (.25 if s * a > 0 else -.1) * np.sign(a), 58 * (1 - .52 * u) * (.62 + u * .8 if u < .4 else 1), 6.2, k[(i + j) % 4], s * 8) for s in (-1, 1)]
        stem(c, P[::3] + [P[-1]], 3.4, '8aa85a')
def callas(c, q):
    for i in range(24): leaf(c, 128 + q.uniform(-74, 74), 256, q.uniform(-.62, .62), q.uniform(84, 156), 34, pick(q, ('2f6e38', '3f8544', '285f30', '4f9a50')), q.uniform(-12, 12), .58)
    for i in range(10): x, y = 26 + 204 * ((i * .618) % 1), q.uniform(24, 100); stem(c, [(128 + (x - 128) * .6, 250), (x, y + 18)], 4, '5a9a48'); c.save(); c.translate(x, y); c.rotate(q.uniform(-.4, .4)); c.move_to(0, 28); c.curve_to(-20, 6, -18, -14, -2, -16); c.curve_to(10, -26, 22, -16, 16, 0); c.curve_to(12, 12, 6, 20, 0, 28); c.set_source_rgb(*hx('f4d21e')); c.fill(); blob(c, 1, -4, 9, 6, 'd8a80e', .9); c.restore()
def moths(c, q):
    for i in range(12): leaf(c, 128 + q.uniform(-40, 40), 256, q.uniform(-1.4, 1.4), q.uniform(60, 104), 30, pick(q, ('2c6236', '39763e', '4a8a48')), 0, .55)
    for i in range(7):
        d = 1 if i % 2 else -1; x, y = 128 + d * q.uniform(20, 96), q.uniform(22, 70); P = [(128 + d * 6, 250), (128 + d * 6, 130), (128 + d * 20, y), (x, y + 26)]; stem(c, P, 2.6, '5f7a3e'); k = ('f6f2f4', 'f6f2f4', 'c42a9a', 'e07ac0')[i % 4]
        for u in np.linspace(.5, 1, 6): v = 1 - u; X, Y = (sum(w * p[t] for w, p in zip((v ** 3, 3 * v * v * u, 3 * v * u * u, u ** 3), P)) for t in (0, 1)); X, Y = X + q.uniform(-9, 9), Y + q.uniform(-4, 13); star(c, X, Y, 15.5, 5, k, .86, q.uniform(0, 1), 'a8186a' if k[0] == 'f' else 'f4e8b0', .92)
def spikes(c, q):
    """cymbidiums: long thin leaves, heads of small flowers, yellow and pink"""
    for i in range(60): d = q.uniform(-1.0, 1.0); leaf(c, 128 + d * 34, 257, d, q.uniform(110, 190), 7, pick(q, ('3a7a3c', '4f9348', '2c6430', '6aa858')), d * 30, .4)
    for i, (x, y) in enumerate(((58, 66), (108, 40), (158, 46), (206, 74), (84, 112), (184, 116))):
        k = (('f0cc2a', 'f8e060', 'd8ac1a'), ('f0a0c0', 'f8c4d8', 'e07aa4'))[i % 2]; stem(c, [(128 + (x - 128) * .5, 250), (x, y + 30)], 4, '7a9a48'); [star(c, x + q.normal(0, 13), y + q.uniform(-34, 40), 13, 5, pick(q, k), .8, q.uniform(0, 1), 'b03a4a' if i % 2 else 'c86a1a', .9) for j in range(20)]
def cactus(c, q):
    """flat jointed branches arching out, a pink flower at the end of each"""
    for i in range(34):
        a = q.uniform(-1.35, 1.35); x, y, t = 128 + a * 14, 250, a * .5; k = pick(q, ('2f5f38', '3d7544', '274f2e', '4b8850'))
        for j in range(5): leaf(c, x, y, t, 31, 17, k, 0, .55); x, y = x + np.sin(t) * 27, y - np.cos(t) * 27; t += a * .30 + (.12 if a > 0 else -.12)
        if i % 2: leaf(c, x, y, t, 27, 11, pick(q, ('e02a5a', 'd01c48', 'f04a78'))); star(c, x + np.sin(t) * 18, y - np.cos(t) * 18, 11, 5, 'f05a86', .5, t)
def broad(c, q):
    for a, l, w in ((-1.15, 170, 58), (1.1, 176, 60), (-.72, 214, 66), (.70, 220, 66), (-.30, 238, 70), (.32, 232, 68), (0, 214, 62)): k = pick(q, ('5fa04a', '74b456', '4c8c40', '86c260')); leaf(c, 128 + a * 8, 254, a, l, w, k, a * 26, .60); [stem(c, [(128 + a * 8 + np.sin(a) * l * u, 254 - np.cos(a) * l * u), (128 + a * 8 + np.sin(a) * l * (u + .1) + s * w * .34 * np.cos(a), 254 - np.cos(a) * l * (u + .1) + s * w * .34 * np.sin(a))], 1., '3f7a38') for u in np.arange(.2, .85, .09) for s in (-1, 1)]
def azalea(c, q):
    for i in range(420): t, r = q.uniform(0, 6.28), 102 * np.sqrt(q.uniform(0, 1)); x, y = 128 + r * np.cos(t), 134 + r * np.sin(t) * .86; leaf(c, x, y, q.uniform(0, 6.28), 19, 9, pick(q, ('2d5a30', '3a6e38', '234a28', '4d8246')))
    for i in range(38): t, r = q.uniform(0, 6.28), 96 * np.sqrt(q.uniform(0, 1)); star(c, 128 + r * np.cos(t), 126 + r * np.sin(t) * .84, 17, 5, pick(q, ('e02a7a', 'f0589a', 'c81c62', 'f07ab0')), .82, q.uniform(0, 1), 'f8c0d8')
    c.move_to(86, 212); c.line_to(170, 212); c.line_to(158, 256); c.line_to(98, 256); c.close_path(); c.set_source_rgb(*hx('a85c3a')); c.fill()
def cabbage(c, q, inner):
    """an ornamental cabbage from above"""
    for k, (n, r, w) in enumerate(((9, 122, 74), (9, 104, 70), (8, 86, 62))): [leaf(c, 128, 128, i * 6.283 / n + k * .36 + q.uniform(-.08, .08), r * q.uniform(.94, 1.04), w, pick(q, (('5f8a78', '6f9a84', '4f7a68'), ('6f9c80', '5f8c74', '7fa88c'), ('84ac8e', '74a084', '94b89a'))[k]), 0, .62) for i in range(n)]
    for k, (n, r, w) in enumerate(((8, 66, 50), (7, 50, 42), (6, 34, 30), (5, 20, 20))): [leaf(c, 128, 128, i * 6.283 / n + k * .5 + q.uniform(-.1, .1), r * q.uniform(.92, 1.06), w, inner[(k + i % 2) % len(inner)], 0, .6) for i in range(n)]
def peach(c, q):
    """bare branches of peach, buds and blossom on them"""
    def branch(x, y, a, l, w):
        X, Y = x + np.sin(a) * l, y - np.cos(a) * l; stem(c, [(x, y), (X, Y)], w, pick(q, ('5a4438', '6a5244', '4a382e')))
        if w > 1.3: [branch(X, Y, a + q.uniform(.2, .6) * s, l * q.uniform(.66, .84), w * .66) for s in (-1, 1)]; q.random() < .5 and branch(X, Y, a + q.uniform(-.1, .1), l * .8, w * .6)
        for i in range(3): u = q.uniform(.1, 1); star(c, x + (X - x) * u, y + (Y - y) * u, q.uniform(4, 6.5), 5, pick(q, ('f06a96', 'f490b0', 'e0487a')), .9, q.uniform(0, 1)) if q.random() < .62 else None
    [branch(128 + d * 12, 256, d * .42, 66, 6.5) for d in (-1, 0, 1)]
def quat(c, q):
    """a kumquat tree in fruit, a cone of dark leaves"""
    w = lambda y: 104 * min(1, ((y - 4) / 200) ** .72) * (1 if y < 214 else 1 - (y - 214) / 90)
    for i in range(1500): y = 8 + 236 * q.uniform(0, 1) ** .72; x = 128 + q.uniform(-1, 1) * w(y); leaf(c, x, y, q.uniform(-2.4, 2.4), q.uniform(13, 23), 8.5, pick(q, ('24532a', '2f6a32', '3a7c3a', '1c4422', '4a8c44')))
    for i in range(150): y = 20 + 214 * q.uniform(0, 1) ** .78; x = 128 + q.uniform(-.97, .97) * w(y); R = q.uniform(4.6, 6.4); k = pick(q, ('f09a1e', 'f4ae34', 'e8861a', 'f8bc48')); blob(c, x + .6, y + 1.2, R, R, '14280f', .4); blob(c, x, y, R, R, k); blob(c, x - R * .3, y - R * .3, R * .3, R * .3, 'ffffff', .55)
def mossy(c, q):
    """low grass with a fern or two"""
    for i in range(420): x, l = q.uniform(0, 256), q.uniform(40, 130); leaf(c, x, 257, q.uniform(-.7, .7), l, 5, pick(q, ('6f8a3e', '5a7434', '86a050', '4c642c', '98a85a')), q.uniform(-16, 16))
    for i in range(9): a = (i - 4) * .33; [leaf(c, 128 + np.sin(a) * 150 * u, 252 - np.cos(a) * 170 * u + 40 * u * u * abs(a), a + d * 1.0, 34 * (1.05 - u), 7, pick(q, ('4a7c3a', '5f9448', '3a6a30'))) for u in np.linspace(.12, 1, 17) for d in (-1, 1)]
def lotus(c, q):
    """water lilies over their leaves"""
    for i in range(26): x, y = q.uniform(20, 236), q.uniform(196, 246); blob(c, x, y, q.uniform(18, 34), q.uniform(5, 9), pick(q, ('5a7a3e', '6a5a44', '7a4c4a', '4a6a34', '86924e')))
    for x, y, r in ((62, 150, 34), (150, 128, 38), (206, 166, 30), (112, 186, 26)): stem(c, [(x, y + 10), (x + 4, 236)], 4, '6a5a3a'); star(c, x, y, r, 9, None, .36, .2, 'f4d040', .62, ('e0509a', 'f07ab4', 'd03a84')); star(c, x, y - 3, r * .66, 7, 'f49ac8', .40, .5, 'f4d040', .7)
DRAW = dict(tulip_r=lambda c, q: tulips(c, q, ('c8142a', 'e02238', 'b01024')), tulip_p=lambda c, q: tulips(c, q, ('f08cb4', 'f4a8c6', 'f8d0de', 'e87aa8')), tulip_y=lambda c, q: tulips(c, q, ('f4c81e', 'f8dc48', 'e8b414', 'f0642a')), lily_r=lambda c, q: lilies(c, q, ('c8283c', 'd84050', 'b01c30')), lily_m=lambda c, q: lilies(c, q, ('f0a0c0', 'f8dce6', 'f4ecd0', 'f0dc7a', 'e87aa6'), True),
    poin_r=lambda c, q: poinsettia(c, q, ('c81428', 'e02234', 'b00e20', 'd81a30')), poin_c=lambda c, q: poinsettia(c, q, ('f0ecc8', 'f8f4da', 'e4e0b0', 'f4f0d0')), brom=bromeliad, claw=claws, rice=rice, reed=reeds, bamboo=bamboo, areca=areca, calla=callas, moth=moths, spike=spikes, cactus=cactus, broad=broad, azalea=azalea,
    cab_w=lambda c, q: cabbage(c, q, ('f0f2dc', 'f8f6e8', 'e6ead0', 'f4e8d4')), cab_v=lambda c, q: cabbage(c, q, ('b03a9a', 'c858b0', '982a86', 'd87ac4')), peach=peach, quat=quat, mossy=mossy, lotus=lotus)
def flora():
    A = np.zeros((H * S, W * S, 4), np.uint8)
    for i, (n, (x, y, w, h)) in enumerate(CELL.items()):
        s, c = surf(w * S * 2, h * S * 2); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.scale(2, 2); DRAW[n](c, np.random.default_rng(100 + i)); p = np.ndarray((h * S * 2, w * S * 2, 4), np.uint8, s.get_data())
        p = cv2.resize(p, (w * S, h * S), interpolation=cv2.INTER_AREA).astype(np.float32); a = p[..., 3:]; v = p[..., :3].copy(); k = a / 255.; m, r = v.copy(), k.copy()
        for f in (2, 4, 8, 16, 32): m, r = m + .02 * cv2.GaussianBlur(v, (0, 0), f), r + .02 * cv2.GaussianBlur(k, (0, 0), f)[..., None]                       # (what is clear takes the colour of what is beside it, or every edge would be dark)
        A[y * S:(y + h) * S, x * S:(x + w) * S] = np.dstack([np.clip(m / np.maximum(r, 1e-4), 0, 255)[..., ::-1], a]).round().astype(np.uint8)
    from PIL import Image; f = '/home/claude/vb/make/tex/t_flora.webp'; Image.fromarray(A, 'RGBA').save(f, quality=82, method=6, exact=True); print('t_flora', A.shape, os.path.getsize(f) // 1000, 'kB'); return A
def scattered(name, base, cols, n, size, seed, light=.25, q_=82, dark=.35):
    """small round things strewn close, the picture meeting itself at its rims"""
    s, c = surf(512, 512); rect(c, 0, 0, 512, 512, base); q = np.random.default_rng(seed)
    for i in range(n):
        x, y, r = q.uniform(0, 512), q.uniform(0, 512), q.uniform(*size); e, t, k = q.uniform(.65, 1), q.uniform(0, 3.14), pick(q, cols)
        for dx in (-512, 0, 512):
            for dy in (-512, 0, 512):
                if -30 < x + dx < 542 and -30 < y + dy < 542: blob(c, x + dx + r * .12, y + dy + r * .2, r * 1.06, r * e * 1.06, '000000', dark, t); blob(c, x + dx, y + dy, r, r * e, k, 1, t); blob(c, x + dx - r * .22, y + dy - r * .24, r * .5, r * e * .42, 'ffffff', light, t)
    save(name, arr(s), q_)
def sod():
    """turf laid in squares some days before: olive, thin at its seams, earth here and there"""
    s, c = surf(512, 512); rect(c, 0, 0, 512, 512, '5f6a34'); q = np.random.default_rng(31)
    for i in range(4):
        for j in range(4): rect(c, i * 128, j * 128, 128, 128, pick(q, ('66723a', '5a6832', '6f7640', '61703a')), .75)
    for i in range(9000):
        x, y, a, l, k = q.uniform(0, 512), q.uniform(0, 512), q.uniform(-1.2, 1.2), q.uniform(6, 15), pick(q, ('7d8a48', '55632e', '8f9654', '4b5a2a', '6f8040', '97945c')); c.set_source_rgba(*hx(k), .8); c.set_line_width(q.uniform(1, 2.1))
        for dx in (-512, 0, 512):
            for dy in (-512, 0, 512):
                if -20 < x + dx < 532 and -20 < y + dy < 532: c.move_to(x + dx, y + dy); c.line_to(x + dx + np.sin(a) * l, y + dy - np.cos(a) * l); c.stroke()
    for k in range(4): [rect(c, k * 128 - 2 + q.uniform(-2, 2) if v else t * 8, t * 8 if v else k * 128 - 2 + q.uniform(-2, 2), q.uniform(2, 5) if v else 8, 8 if v else q.uniform(2, 5), '6a5838', q.uniform(.0, .5)) for v in (0, 1) for t in range(64)]
    save('t_sod', arr(s), 80)
def water():
    """still water under trees on a grey day: green, the sky white in it between the trunks"""
    q = np.random.default_rng(17); a = np.full((512, 512, 3), (98, 108, 58), np.float32); y, x = np.mgrid[0:512, 0:512]; b = np.zeros((512, 512), np.float32)
    for i in range(26): X, w, y0, y1 = q.uniform(0, 512), q.uniform(8, 44), q.uniform(-80, 380), 0; y1 = y0 + q.uniform(90, 300); d = np.minimum(np.abs(x - X - 9 * np.sin(y / 23 + i)), 512 - np.abs(x - X)); v = np.minimum(np.abs(y - (y0 + y1) / 2), 512 - np.abs(y - (y0 + y1) / 2)); b += np.clip(1 - d / w, 0, 1) * np.clip(1.4 - 2 * v / (y1 - y0), 0, 1) * q.uniform(.4, .95)
    b = np.clip(cv2.GaussianBlur(np.tile(b, (3, 3)), (0, 0), 3)[512:1024, 512:1024] * (.85 + .15 * np.sin(y * .9 + 4 * np.sin(x * .05))), 0, 1)[..., None]; a = a * (1 - b) + np.float32((214, 220, 206)) * b; save('t_pond', a.clip(0, 255).astype(np.uint8)[..., ::-1], 82)
def scroll():
    """the sheet of the scroll: a dragon of gold on cream, no more than its shape"""
    s, c = surf(512, 384); rect(c, 0, 0, 512, 384, 'efe3bf'); q = np.random.default_rng(4); [rect(c, q.uniform(0, 512), q.uniform(0, 384), q.uniform(20, 120), 1.2, 'd8c898', .5) for i in range(140)]; c.set_line_cap(1); c.set_line_join(1)
    P = [(70, 250), (120, 170), (190, 210), (240, 260), (300, 200), (340, 150), (400, 180), (440, 130)]
    for w, k in ((34, 'd89a1e'), (22, 'ecb83a')):
        c.move_to(*P[0]); [c.curve_to(P[i][0] + (P[i + 1][0] - P[i][0]) * .5, P[i][1], P[i][0] + (P[i + 1][0] - P[i][0]) * .5, P[i + 1][1], *P[i + 1]) for i in range(7)]; c.set_source_rgb(*hx(k)); c.set_line_width(w); c.stroke()
    for i in range(22): u = i / 21 * 6.99; j = int(u); f = u - j; f = f * f * (3 - 2 * f); x = P[j][0] + (P[j + 1][0] - P[j][0]) * (u - j); y = P[j][1] + (P[j + 1][1] - P[j][1]) * f; leaf(c, x, y - 10, .5, 26, 10, 'e0a024');
    for x, y in ((160, 200), (260, 250), (370, 170)): [leaf(c, x, y + 8, 3.14 + d, 48, 12, 'd89a1e', 8) for d in (-.6, 0, .6)]
    blob(c, 446, 122, 30, 22, 'e8b030', 1, -.4); [leaf(c, 440, 110, a, 46, 9, 'd89a1e', 10) for a in (-1.1, -.7, -.3)]; leaf(c, 470, 124, 1.9, 34, 14, 'd89a1e'); blob(c, 454, 116, 4, 4, '5a2a10'); [leaf(c, 60, 258, a, 40, 14, 'd89a1e') for a in (-2.2, -1.6, -1.0)]; save('t_scroll', arr(s), 86)
def mum():
    """a green chrysanthemum's round head, yellow buds in it"""
    s, c = surf(256, 256); rect(c, 0, 0, 256, 256, '2f6428'); q = np.random.default_rng(6); w = lambda f, x, y: [f(x + dx, y + dy) for dx in (-256, 0, 256) for dy in (-256, 0, 256) if -30 < x + dx < 286 and -30 < y + dy < 286]
    for i in range(900): x, y, a, l, k = q.uniform(0, 256), q.uniform(0, 256), q.uniform(0, 6.28), q.uniform(11, 21), pick(q, ('3f8030', '54963a', '2a5a24', '6aa844')); w(lambda X, Y: leaf(c, X, Y, a, l, l * .42, k), x, y)
    for i in range(420): x, y, R, k = q.uniform(0, 256), q.uniform(0, 256), q.uniform(2.2, 4.4), pick(q, ('e8d23a', 'd8e06a', 'c8c83a')); w(lambda X, Y: (blob(c, X + R * .12, Y + R * .22, R * 1.05, R * 1.05, '102010', .35), blob(c, X, Y, R, R, k), blob(c, X - R * .3, Y - R * .3, R * .32, R * .32, 'ffffff', .5)), x, y)
    save('t_mum', arr(s), 84)
def weave():
    """strips of bamboo plaited over and under"""
    s, c = surf(256, 256); rect(c, 0, 0, 256, 256, '8a6238'); q = np.random.default_rng(8)
    for j in range(16):
        for i in range(16): x, y = i * 16, j * 16; k = pick(q, ('c89a5c', 'b8894c', 'd4a868', 'c09254')); over = (i + j) % 2; rect(c, x + (0 if over else 2), y + (2 if over else 0), 16 if over else 12, 12 if over else 16, k); rect(c, x + (0 if over else 2), y + (2 if over else 0), 16 if over else 3, 3 if over else 16, 'ecd09a', .45)
    save('t_weave', arr(s), 84)
def stream():
    """the stream of flowers: petals and leaves laid like scales, pale green to the rims, cream, a line of lotuses down its middle; meets itself along the way"""
    s, c = surf(256, 512); rect(c, 0, 0, 256, 512, 'a8c4a4'); q = np.random.default_rng(12)
    for i in range(1500):
        x, y = q.uniform(0, 256), q.uniform(0, 512); d = abs(x - 128) / 128; k = pick(q, ('8fb894', 'b8d4b0', '9cc4a4', 'c8dcc0', '7aa886') if d > .52 else ('e4d8b8', 'd8c8a0', 'f0e8d0', 'c8d4b0'))
        for dy in (-512, 0, 512): leaf(c, x, y + dy, q.uniform(-.5, .5) + 3.14, q.uniform(13, 21), 13, k)
    for i in range(34):
        x, y = 128 + 26 * np.sin(i * .37) + q.normal(0, 15), (i * 15.06) % 512; k = pick(q, ('e85aa0', 'f08abc', 'd83a86', 'f4c0d8', '9a4ab8', 'e03a4a'))
        for dy in (-512, 0, 512): star(c, x, y + dy, q.uniform(9, 15), 8, k, .52, q.uniform(0, 1), 'f4e08a')
    save('t_stream', arr(s), 84)
def drumhead():
    """black skin, a star of silver rays, a ring of teeth about it"""
    s, c = surf(512, 512); rect(c, 0, 0, 512, 512, '14100f'); blob(c, 256, 256, 250, 250, '2a2624'); q = np.random.default_rng(3); [blob(c, q.uniform(60, 450), q.uniform(60, 450), q.uniform(20, 60), q.uniform(10, 30), '3a3532', .35) for i in range(30)]; k = 'b9b4ac'
    for i in range(24): a = i * 6.283 / 24; c.move_to(256 + 226 * np.cos(a - .10), 256 + 226 * np.sin(a - .10)); c.line_to(256 + 176 * np.cos(a), 256 + 176 * np.sin(a)); c.line_to(256 + 226 * np.cos(a + .10), 256 + 226 * np.sin(a + .10)); c.close_path(); c.set_source_rgb(*hx(k)); c.fill()
    for i in range(12): a = i * 6.283 / 12; c.move_to(256 + 44 * np.cos(a - .20), 256 + 44 * np.sin(a - .20)); c.line_to(256 + 128 * np.cos(a), 256 + 128 * np.sin(a)); c.line_to(256 + 44 * np.cos(a + .20), 256 + 44 * np.sin(a + .20)); c.close_path(); c.set_source_rgb(*hx(k)); c.fill(); blob(c, 256 + 30 * np.cos(a), 256 + 30 * np.sin(a), 5, 5, k)
    blob(c, 256, 256, 14, 14, k); c.arc(256, 256, 232, 0, 7); c.set_source_rgb(*hx('8f8a82')); c.set_line_width(4); c.stroke(); save('t_drum', arr(s), 86)
SAY = [('b8161c', 'CHỦ TỊCH HỒ CHÍ MINH VĨ ĐẠI SỐNG MÃI TRONG SỰ NGHIỆP CỦA CHÚNG TA', 'f4d43a'), ('b8161c', 'THIẾT THỰC KỶ NIỆM 1000 NĂM THĂNG LONG – HÀ NỘI', 'f4d43a'), ('b8161c', 'CHÀO NĂM MỚI 2010', 'f4d43a'), ('1f6fc0', 'LỄ HỘI PHỐ HOA HÀ NỘI', 'f4f4f0')]
def says():
    """what hung across the street: long bands; and what hung down from the lamps: a red one, a blue one, one in three colours"""
    s, c = surf(1024, 256)
    for i, (b, t, k) in enumerate(SAY): rect(c, 0, i * 64, 1024, 64, b); text(c, t, 512, i * 64 + 44, 34, k, fit=960)
    save('t_say', arr(s), 88); s, c = surf(384, 512); rect(c, 0, 0, 128, 512, 'c4181e'); rect(c, 128, 0, 128, 512, '1f7ac8'); rect(c, 256, 0, 128, 512, 'f0b428'); rect(c, 256, 190, 128, 190, 'd8401e'); rect(c, 256, 380, 128, 132, '2a5aa8')
    for i, k in ((0, 'f4d43a'), (1, 'f4f4f0')): [text(c, t, 64 + i * 128, 70 + j * 42, 30, k, fit=112) for j, t in enumerate(('CHÀO', 'NĂM MỚI', '2010') if i == 0 else ('PHỐ', 'HOA', 'HÀ NỘI'))]
    text(c, '1000 NĂM', 320, 60, 30, 'a01c18', fit=112); text(c, 'THĂNG LONG', 320, 96, 26, 'a01c18', fit=112); text(c, 'HÀ NỘI', 320, 130, 28, 'a01c18', fit=112); [rect(c, 272, 214 + j * 22, 96 - (j % 3) * 14, 6, 'f8e6b0', .8) for j in range(7)]; save('t_flags', arr(s), 88)
def new_year():
    """for tet.py: the flag; streamers red and blue; bands of cloth, the last the letters over the stage"""
    s, c = surf(192, 128); rect(c, 0, 0, 192, 128, 'd01c1e'); [(c.line_to if i else c.move_to)(96 + (38 if i % 2 == 0 else 14.5) * np.sin(i * np.pi / 5), 64 - (38 if i % 2 == 0 else 14.5) * np.cos(i * np.pi / 5)) for i in range(10)]; c.close_path(); c.set_source_rgb(*hx('ffe21e')); c.fill(); save('t_co', arr(s), 90)
    s, c = surf(384, 512); rect(c, 0, 0, 128, 512, 'c4181e'); rect(c, 128, 0, 128, 512, '1f6ac0'); rect(c, 256, 0, 128, 512, 'c4181e'); [text(c, t, 64, 96 + j * 46, 34, 'f4d43a', fit=112) for j, t in enumerate(('CHÀO', 'XUÂN', 'TÂN', 'MÃO'))]; blob(c, 192, 110, 34, 34, 'f0c83a'); blob(c, 192, 110, 24, 24, 'd8302a'); [stem(c, [(192 + 38 * np.cos(a), 110 + 38 * np.sin(a)), (192 + 50 * np.cos(a), 110 + 50 * np.sin(a))], 5, 'f0c83a') for a in np.arange(12) * np.pi / 6]; [text(c, t, 192, 220 + j * 40, 28, 'f4f4f0', fit=112) for j, t in enumerate(('MỪNG', 'XUÂN'))]; save('t_tet', arr(s), 88)
    s, c = surf(1024, 512)
    for i, t in enumerate(('MỪNG ĐẤT NƯỚC · MỪNG ĐẢNG · MỪNG XUÂN', 'MỪNG ĐẢNG · MỪNG XUÂN TÂN MÃO 2011', 'CHÚC MỪNG NĂM MỚI', 'XUÂN TÂN MÃO 2011')): rect(c, 0, i * 128, 1024, 128, 'b8161c'); text(c, t, 512, i * 128 + 86, 62 if i < 3 else 88, 'f8dc3a', fit=940)
    save('t_xuan', arr(s), 88)
if __name__ == '__main__':
    A = flora(); scattered('t_pebble', 'cfccc4', ('f6f5f0', 'eceae4', 'fbfaf7', 'dedbd2'), 1500, (7, 13), 2); scattered('t_gravel', 'c89084', ('e4aca0', 'd89a8e', 'f0c0b4', 'c88a7e', 'dca498'), 5200, (3, 6), 3, .18, 74, .22); scattered('t_mumy', '3f7030', ('f4cc1e', 'f8dc3a', 'e8b812', 'f4d428', '5a9440'), 2300, (6, 10), 5, .25)
    sod(); water(); scroll(); mum(); drumhead(); says(); weave(); stream(); new_year()
    if os.environ.get('SHOW'): k = A[..., 3:] / 255.; cv2.imwrite(os.environ['SHOW'], (150 * (1 - k) + A[..., 2::-1] * k).astype(np.uint8))
