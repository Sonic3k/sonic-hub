"""python3 texcloth.py [name …]: bed linen and cushions of summer 2014, drawn after the photographs of 4/7 and 19/7/2014"""
from tex import *
def bgr(h): return tuple(int(v) for v in hexc(h))
def star(im, x, y, r, a, c):
    P = [(x + math.cos(a + i * math.pi / 5) * r * (1 if i % 2 == 0 else .42), y + math.sin(a + i * math.pi / 5) * r * (1 if i % 2 == 0 else .42)) for i in range(10)]; cv2.fillPoly(im, [np.round(np.array(P) * 16).astype(np.int32)], c, cv2.LINE_AA, 4)
def purplesheet():
    """his bed, 4/7/2014: white with little dark stars, along either edge a purple border of butterflies with a band of lattice; the picture runs 1.6 m along the bed and from edge to edge across it (1.44 m)"""
    W = H = 1024; m = 1.44; Y = lambda v: int(round(v / m * H)); X = lambda u: u / 1.6 * W; im = np.full((H, W, 3), hexc('ebe7ee')).astype(np.uint8).copy(); rs = np.random.default_rng(4); pu, pd, li, fl = bgr('722f7d'), bgr('622870'), bgr('b08fbd'), bgr('cba6d6'); px = lambda v: v / m * H
    n = 16; rows = int((m - .62) / .052)
    for j in range(rows + 1):
        for i in range(n): u = (i + .5 * (j % 2)) * 1.6 / n; v = .335 + j * .052; star(im, X(u), px(v), 7.4, rs.uniform(0, 6), bgr('3a3242') if (i + j) % 3 else bgr('5b5264')); star(im, X(u + .05), px(v), 6.4, rs.uniform(0, 6), bgr('d3cbd8'))
    for i in range(n): star(im, X((i + .5) * 1.6 / n), px(.034), 7, rs.uniform(0, 6), bgr('3a3242')); star(im, X((i + .5) * 1.6 / n), px(m - .034), 7, rs.uniform(0, 6), bgr('3a3242'))
    for s in (0, 1):
        q = (lambda v: v) if not s else (lambda v: m - v); bar = lambda a, b, c: cv2.rectangle(im, (0, min(Y(q(a)), Y(q(b)))), (W, max(Y(q(a)), Y(q(b)))), c, -1)
        bar(.070, .292, pu); bar(.112, .150, pd)
        for i in range(0, W, 16): cv2.line(im, (i, Y(q(.114))), (i + 16, Y(q(.148))), li, 2, cv2.LINE_AA); cv2.line(im, (i + 16, Y(q(.114))), (i, Y(q(.148))), li, 2, cv2.LINE_AA)
        for v in (.113, .149): cv2.line(im, (0, Y(q(v))), (W, Y(q(v))), li, 2, cv2.LINE_AA)
        for i in range(0, W, 13): cv2.circle(im, (i, Y(q(.293))), 6, pu, -1, cv2.LINE_AA)
        for i in range(12):                                                          # butterflies, scrolls, dots
            x, y = X((i + .5) * 1.6 / 12), px(q(.190 if i % 2 else .245)); a = rs.uniform(-.6, .6)
            for d, r in ((-.75, 17), (.75, 17), (-2.0, 11), (2.0, 11)): e = a + d - math.pi / 2; cv2.ellipse(im, (int(x + math.cos(e) * r * .62), int(y + math.sin(e) * r * .62)), (int(r * .62), int(r * .36)), math.degrees(e), 0, 360, fl, -1, cv2.LINE_AA)
            for _ in range(7): cv2.circle(im, (int(x + rs.uniform(-44, 44)), int(px(q(rs.uniform(.162, .280))))), 2, bgr('9c6cab'), -1, cv2.LINE_AA)
            cv2.ellipse(im, (int(x + 42), int(px(q(.215)))), (20, 13), rs.uniform(0, 180), 20, 260, bgr('86489a'), 2, cv2.LINE_AA)
    f = fbm(H, W, 20, 20, 221, 3); save('purplesheet', im * (.91 + .07 * weave((H, W)) + (f - .5) * .06)[..., None], 86)
def lilacsheet():
    """the other bed, 19/7/2014: a broad purple stripe at either edge between white and pale green, a thin line further in; edge to edge across 1.5 m"""
    W = H = 768; m = 1.5; y = (np.arange(H) + .5) / H * m; y = np.minimum(y, m - y); c = np.full((H, 3), hexc('dbe3e2')); c[y < .115] = hexc('dccfe4'); c[(y > .115) & (y < .255)] = hexc('7f4d93'); c[(y > .435) & (y < .443)] = hexc('8a5a9c'); f = fbm(H, W, 14, 9, 261, 3); g = fbm(H, W, 60, 7, 263, 3)
    save('lilacsheet', c[:, None] * (.90 + .07 * weave((H, W)) + (f - .5) * .14 + (g - .5) * .10)[..., None], 84)
def yellowquilt():
    """the thin quilt folded at the bed's head, 4/7/2014: yellow, pale bands edged with lavender running one way across it, sewn in diamonds"""
    S = 512; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; c = np.full((S, S, 3), hexc('d9cd58')).astype(np.float32); f = fbm(S, S, 12, 12, 271, 3); t = y + .010 * np.sin(x * 6.283 * 2)
    for o in (0., .5):
        for a, b, col, k in ((.10, .27, 'e9ebe2', .95), (.100, .116, 'a99db0', .8), (.135, .143, 'b7b2c4', .6), (.180, .196, 'c6d2d6', .8), (.254, .270, 'a99db0', .8), (.40, .404, 'b3a748', .5)): w = np.clip((t - a - o) * S / 3, 0, 1) * np.clip((b + o - t) * S / 3, 0, 1) * k; c = c * (1 - w[..., None]) + np.float32(hexc(col)) * w[..., None]
    q = np.minimum(np.abs(((x + y) * 4) % 1 - .5), np.abs(((x - y) * 4) % 1 - .5)); save('yellowquilt', c * (.84 + .13 * np.clip(q * 5, 0, 1) + (f - .5) * .12 + .05 * weave((S, S)))[..., None], 84)
def leafline():
    """the grey cushion with the outlines of leaves, 4/7/2014"""
    S = 512; im = np.full((S, S, 3), hexc('5f6362')).astype(np.uint8).copy(); rs = np.random.default_rng(31); col = bgr('a7aba6')
    for x, y, r, a in ((130, 120, 110, .5), (350, 100, 95, 2.4), (420, 290, 120, 4.1), (200, 330, 125, 5.4), (70, 430, 95, 1.2), (330, 440, 100, 3.3), (20, 250, 80, .1), (500, 460, 80, 5.0), (250, 210, 70, 1.7)):
        o = np.array([x, y], float); u = np.array([math.cos(a), math.sin(a)]); n = np.array([-u[1], u[0]]); t = np.linspace(0, 1, 40); w = r * .42 * np.sin(np.pi * t ** .8); A = [o + u * r * (2 * q - 1) + n * p for q, p in zip(t, w)]; B = [o + u * r * (2 * q - 1) - n * p for q, p in zip(t, w)]; pt = lambda L: [np.round(np.array(L) * 16).astype(np.int32)]
        for L in (A, B, [o - u * r * 1.2, o + u * r]): cv2.polylines(im, pt(L), False, col, 2, cv2.LINE_AA, 4)
        for q in (.18, .32, .46, .60, .74, .86):
            i = int(q * 39); j = min(39, i + 5)
            for L in (A, B): cv2.polylines(im, pt([o + u * r * (2 * t[i] - 1), L[j] * .92 + (o + u * r * (2 * t[j] - 1)) * .08]), False, col, 1, cv2.LINE_AA, 4)
    save('leafline', im * (.90 + .10 * weave((S, S)))[..., None], 84)
def plaid():
    """the parents' bed, 4/7/2014: blue-grey crossed every 7 cm by white lines"""
    S = 512; c = np.full((S, S, 3), hexc('a3aeb0')).astype(np.float32); y, x = np.mgrid[0:S, 0:S]; q = S // 8; k = np.maximum(((x % q) < 7) * 1., ((y % q) < 7) * 1.) * .86; c = c * (1 - k[..., None]) + np.float32(hexc('eef1f1')) * k[..., None]; save('gridsheet', cv2.GaussianBlur(c, (0, 0), .8) * (.92 + .08 * weave((S, S)))[..., None], 84)
def bloomcal():
    """the sheet calendar in the parents' room, 4/7/2014: a tall glass of pale roses, a smaller one of purple flowers, small print (not to be read)"""
    W, H = 340, 500; im = np.full((H, W, 3), hexc('eceef0')).astype(np.uint8).copy(); rs = np.random.default_rng(12); g = bgr('4c6a3a')
    cv2.fillPoly(im, [np.array([(78, 210), (112, 210), (100, 330), (92, 330)])], bgr('5a6a58')); [cv2.line(im, (95, 215), (int(95 + rs.normal(0, 34)), int(150 + rs.normal(0, 24))), g, 2, cv2.LINE_AA) for _ in range(26)]
    for _ in range(46): x, y, r = 95 + rs.normal(0, 30), 145 + rs.normal(0, 26), rs.uniform(7, 12); c = bgr(('e9d9a0', 'f1ebdb', 'd9c06a', 'efe3bd')[rs.integers(4)]); cv2.circle(im, (int(x), int(y)), int(r), c, -1, cv2.LINE_AA); cv2.circle(im, (int(x + 1), int(y + 1)), int(r * .45), tuple(int(v * .86) for v in c), 1, cv2.LINE_AA)
    cv2.fillPoly(im, [np.array([(240, 105), (262, 105), (258, 175), (246, 175)])], bgr('8a93a8')); [cv2.line(im, (251, 110), (int(251 + rs.normal(0, 22)), int(62 + rs.normal(0, 10))), g, 1, cv2.LINE_AA) for _ in range(12)]
    for _ in range(26): cv2.circle(im, (int(251 + rs.normal(0, 20)), int(46 + rs.normal(0, 10))), int(rs.uniform(5, 9)), bgr(('6a3a72', '7f4a8a', '55306a')[rs.integers(3)]), -1, cv2.LINE_AA)
    for y0 in (215, 300):
        cv2.line(im, (196, y0), (318, y0), bgr('6a7a84'), 2)
        for j in range(5): [cv2.rectangle(im, (198 + i * 18, y0 + 12 + j * 12), (206 + i * 18, y0 + 16 + j * 12), bgr('b85a58' if i == 6 else '8f979c'), -1) for i in range(7)]
    cv2.rectangle(im, (142, 352), (162, 372), bgr('b8442e'), -1); [cv2.line(im, (90, y), (300, y), bgr('5a5f66'), 2) for y in (412, 424, 436, 448)]; save('bloomcal', im * (.96 + .05 * fbm(H, W, 6, 6, 281, 3))[..., None], 86)
CLOTH = ('bloomcal', 'purplesheet', 'lilacsheet', 'yellowquilt', 'leafline', 'plaid')
if __name__ == '__main__':
    for f in sys.argv[1:] or CLOTH: globals()[f]()
