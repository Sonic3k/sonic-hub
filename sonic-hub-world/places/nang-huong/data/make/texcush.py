"""python3 texcush.py [name …]: the printed cushions of 2016 (photographs of 25/9/2016), drawn anew in their manner"""
from tex import *
def bgr(h): return tuple(int(v) for v in hexc(h))
def poly(im, P, c): cv2.fillPoly(im, [np.round(np.array(P, float) * 16).astype(np.int32)], c, cv2.LINE_AA, 4)
def curve(P, n=14, closed=True):
    P = np.array(P, float); m = len(P); o = []
    for i in range(m if closed else m - 1):
        a, b, c, d = (P[(i + j) % m] if closed else P[min(max(i + j, 0), m - 1)] for j in (-1, 0, 1, 2)); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o)
def linen(im, seed, k=.09): h, w = im.shape[:2]; return im.astype(np.float32) * (1 - k * .6 + k * weave((h, w)) + (fbm(h, w, 8, 8, seed, 3) - .5) * .06)[..., None]
def flower(im, x, y, r, c, seed, n=6, eye='f0e6c8'):
    q = np.random.default_rng(seed); base = np.array(hexc(c))
    for i in range(n):
        a = i * 6.283 / n + q.uniform(-.2, .2); L = r * q.uniform(.85, 1.1); P = [(x + math.cos(a + d) * L * e, y + math.sin(a + d) * L * e) for d, e in ((0, .08), (-.55, .55), (-.42, .95), (0, 1.02), (.42, .95), (.55, .55))]; poly(im, curve(P), tuple(float(v) for v in np.clip(base * q.uniform(.82, 1.12), 0, 255)))
        for d in (-.2, 0, .2): cv2.line(im, (int(x + math.cos(a + d) * L * .25), int(y + math.sin(a + d) * L * .25)), (int(x + math.cos(a + d) * L * .85), int(y + math.sin(a + d) * L * .85)), tuple(float(v) for v in base * .7), 1, cv2.LINE_AA)
    cv2.circle(im, (int(x), int(y)), int(r * .16), bgr('2c2430'), -1, cv2.LINE_AA); [cv2.circle(im, (int(x + math.cos(b) * r * .24), int(y + math.sin(b) * r * .24)), 2, bgr(eye), -1, cv2.LINE_AA) for b in np.arange(9) * .7]
def cushflower():
    """white linen: an iron lattice across one corner, a coral poppy, two purple anemones on their stalks"""
    S = 512; im = np.full((S, S, 3), hexc('eceae3')).astype(np.uint8).copy(); st = bgr('5f7f4a')
    A, B, C, D_ = np.array([[0, 60], [0, 232], [330, 120], [300, 0]], float); poly(im, [A, B, C, D_, (0, 0)], bgr('cbb9a4'))
    for i in range(13): t = i / 12; a, b = A * (1 - t) + D_ * t, B * (1 - t) + C * t; cv2.line(im, tuple(int(v) for v in a), tuple(int(v) for v in b), bgr('4d3a30'), 6 if i % 4 == 0 else 3, cv2.LINE_AA)
    for i in range(12):
        t, u = i / 12, (i + 1) / 12; a, b, c, d = A * (1 - t) + D_ * t, B * (1 - t) + C * t, A * (1 - u) + D_ * u, B * (1 - u) + C * u; [cv2.line(im, tuple(int(v) for v in p), tuple(int(v) for v in q), bgr('5a463a'), 3, cv2.LINE_AA) for p, q in ((a, d), (b, c))]
    for p, q in ((A, D_), (B, C), ((A + B) / 2, (C + D_) / 2)): cv2.line(im, tuple(int(v) for v in p), tuple(int(v) for v in q), bgr('43322a'), 8, cv2.LINE_AA)
    [flower(im, x, y, r, c, s, 5) for x, y, r, c, s in ((60, 40, 34, 'c8486a', 3), (150, 26, 28, 'd4627c', 4), (236, 40, 30, 'b93c5c', 5))]
    for P in ([(300, 250), (330, 330), (352, 430), (356, 500)], [(388, 330), (372, 400), (358, 500)], [(330, 372), (344, 430), (354, 500)], [(420, 250), (396, 330), (366, 430)], [(440, 300), (400, 360), (366, 440)]): cv2.polylines(im, [np.round(curve(P, closed=False)).astype(np.int32)], False, st, 4, cv2.LINE_AA)
    for x, y, a in ((420, 250, -1.2), (440, 300, -.6), (404, 356, -.3), (336, 400, 3.6), (380, 440, -.5), (430, 226, -1.5)): [cv2.ellipse(im, (int(x + 13 * math.cos(a + d)), int(y + 13 * math.sin(a + d))), (15, 5), math.degrees(a + d), 0, 360, bgr('7d9a5a'), -1, cv2.LINE_AA) for d in (-.7, 0, .7)]
    flower(im, 288, 226, 62, 'e2583e', 7); flower(im, 388, 330, 50, '5a3a86', 8); flower(im, 322, 366, 44, '6f4a9a', 9); save('cushflower', linen(im, 301).clip(0, 255), 84)
def cushdeer():
    """deep teal: a fawn asleep whose antlers grow into a bare white tree"""
    S = 512; im = np.full((S, S, 3), hexc('2f525c')).astype(np.uint8).copy(); w = bgr('e7ebe6'); q = np.random.default_rng(4)
    def twig(x, y, a, L, th, d):
        x1, y1 = x + math.cos(a) * L, y + math.sin(a) * L; cv2.line(im, (int(x * 16), int(y * 16)), (int(x1 * 16), int(y1 * 16)), w, max(2, int(th)), cv2.LINE_AA, 4)
        if d: [twig(x + (x1 - x) * f, y + (y1 - y) * f, a + s * q.uniform(.45, .80), L * q.uniform(.58, .74), th * .74, d - 1) for f, s in ((.55, 1), (.78, -1), (1., .35))]
    twig(330, 300, -2.35, 118, 9, 4); twig(352, 286, -1.75, 108, 9, 4); twig(322, 322, -3.0, 104, 8, 3)
    o, cr = bgr('d98a3c'), bgr('f3eee2'); poly(im, curve([(318, 300), (372, 268), (438, 300), (470, 372), (462, 440), (420, 470), (372, 440), (330, 376)]), o); [poly(im, curve(P), c) for P, c in (([(326, 312), (284, 296), (262, 316), (296, 342), (330, 346)], o), ([(404, 280), (438, 236), (470, 236), (466, 280), (436, 306)], o), ([(320, 318), (290, 306), (276, 318), (300, 332)], cr), ([(418, 282), (442, 250), (460, 250), (456, 278)], cr), ([(384, 352), (420, 352), (448, 404), (450, 448), (418, 466), (386, 436), (372, 396)], cr))]
    [cv2.ellipse(im, c, (17, 10), 18, 10, 170, bgr('33261e'), 5, cv2.LINE_AA) for c in ((362, 360), (434, 344))]; poly(im, curve([(412, 432), (440, 428), (438, 450), (422, 458)]), bgr('2b211d')); save('cushdeer', linen(im, 302).clip(0, 255), 84)
def cushcity():
    """a street's picture printed on linen: cars and a bridge in blues, red and black, postmarks on a sandy ground"""
    S = 512; im = np.full((S, S, 3), hexc('cbbda6')).astype(np.float32).copy(); q = np.random.default_rng(6); im = mix(im, hexc('a59a8a'), fbm(S, S, 5, 5, 303, 4)); im = im.astype(np.uint8).copy(); dk, bl, rd, tq = bgr('2b2d33'), bgr('4d6f8c'), bgr('b23a30'), bgr('5ba3b4')
    poly(im, [(0, 0), (512, 0), (512, 90), (0, 60)], bgr('8a8578')); [cv2.rectangle(im, (int(x), int(110 - h)), (int(x + 30), 118), bgr(c), -1) for x, h, c in ((10, 80, '6f7480'), (52, 58, '8d8a86'), (90, 96, '5d6470'), (134, 66, '7d7a78'), (380, 84, '6a6e78'), (420, 60, '8a8782'), (462, 92, '60656f'))]
    for y0, c, d in ((150, rd, 0), (176, bl, 10), (214, tq, -14)): poly(im, curve([(150 + d, y0 + 40), (180 + d, y0 + 6), (260 + d, y0 - 8), (360 + d, y0 - 4), (440 + d, y0 + 26), (470 + d, y0 + 50), (300 + d, y0 + 56)]), c); poly(im, curve([(215 + d, y0 + 10), (260 + d, y0 - 2), (340 + d, y0), (385 + d, y0 + 18), (300 + d, y0 + 24)]), dk)
    for i in range(9): cv2.line(im, (170 + i * 36, 128), (150 + i * 40, 290), dk, 3, cv2.LINE_AA)
    for x, y, r in ((70, 220, 52), (96, 330, 60), (48, 420, 46)): [cv2.ellipse(im, (int(x + q.normal(0, 10)), int(y + q.normal(0, 10))), (int(r * q.uniform(.5, 1)), int(r * q.uniform(.2, .5))), q.uniform(0, 180), 0, 360, tuple(float(v) for v in np.array(hexc('5f7488')) * q.uniform(.6, 1.2)), int(q.choice([-1, 5])), cv2.LINE_AA) for _ in range(6)]
    for x, y in ((250, 350), (420, 380), (330, 440)): cv2.circle(im, (x, y), 34, bgr('6d675e'), 2, cv2.LINE_AA); cv2.circle(im, (x, y), 26, bgr('6d675e'), 1, cv2.LINE_AA); [cv2.line(im, (x + 40, y - 14 + j * 9), (x + 92, y - 18 + j * 9), bgr('6d675e'), 2, cv2.LINE_AA) for j in range(4)]
    save('cushcity', linen(im, 304).clip(0, 255), 82)
def cushleaf():
    """white with sprays of small leaves in rose red (the armchair's two)"""
    S = 512; im = np.full((S, S, 3), hexc('efe9e4')).astype(np.uint8).copy(); q = np.random.default_rng(8); G = [(x, y) for y in range(20, 512, 74) for x in range(20, 512, 78)]
    for i, (x, y) in enumerate(G):
        x += 36 * ((i // 7) % 2) + q.normal(0, 5); y += q.normal(0, 5); a = q.uniform(0, 6.28); c = bgr(('c9475a', 'd86a78', 'b93a4c')[i % 3])
        for d in (-.62, -.31, 0, .31, .62): L = 34 * (1 - .28 * abs(d)); cv2.ellipse(im, (int(x + math.cos(a + d) * L * .55), int(y + math.sin(a + d) * L * .55)), (int(L * .46), 4), math.degrees(a + d), 0, 360, c, -1, cv2.LINE_AA)
    save('cushleaf', linen(im, 305).clip(0, 255), 84)
if __name__ == '__main__':
    for f in sys.argv[1:] or ('cushflower', 'cushdeer', 'cushcity', 'cushleaf'): globals()[f]()
