"""The pictures the garden wears, drawn here from nothing: clipped box, gravel, marble, a painted wall in the Roman manner (its own drawing, not the one on the spot), vines, oleander. python3 tex.py <folder>"""
import sys, os, math, numpy as np, cv2; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '../../south-bay/data/att')]
import pen; from pen import *
A3 = lambda h: np.array(hexc(h), float)
def scatter(N, n, seed, draw, wrap=True):
    """n small things strewn over a tile of N dots; draw(img, x, y, i, r) is called for every copy that crosses the rim"""
    r = np.random.default_rng(seed); X = r.random((n, 2)) * N
    for i, (x, y) in enumerate(X):
        q = int(r.integers(1 << 30))
        for dx in ((0, N, -N) if wrap else (0,)):
            for dy in ((0, N, -N) if wrap else (0,)):
                if -40 < x + dx < N + 40 and -40 < y + dy < N + 40: draw(x + dx, y + dy, i, np.random.default_rng(q))
def soft(seed, N, sx, sy):
    """noise drawn out along x and y by so many dots, that tiles; 0…1"""
    q = int(3 * max(sx, sy)); a = np.pad(np.random.default_rng(seed).random((N, N)).astype(np.float32), q, mode='wrap'); a = cv2.GaussianBlur(a, (0, 0), sigmaX=sx, sigmaY=sy)[q:-q, q:-q]; return (a - a.min()) / np.ptp(a)
def leafpoly(x, y, L, W, a, n=5):
    t = np.linspace(0, 1, n); w = np.sin(np.pi * t ** .8) * W / 2; c, s = math.cos(a), math.sin(a); u = np.concatenate([t * L, t[::-1] * L]); v = np.concatenate([w, -w[::-1]]); return np.stack([x + c * u - s * v, y + s * u + c * v], 1)
def box():
    """clipped box (Buxus): the shorn skin of a hedge, .64 m a tile, thousands of small oval leaves over the dark inside; and a row of loose tips for its edges"""
    N = 1024; im = np.zeros((N, N, 3), np.float32); im[:] = A3('#1c3009'); H = np.zeros((N, N), np.float32); z = noise(N, N, 210, 1, 3); r0 = np.random.default_rng(2)
    for lay_, (n, lo, hi, L) in enumerate(((5200, '#24420f', '#3c6417', 27), (5600, '#38621a', '#5c8c22', 25), (4600, '#548a1e', '#8fc038', 23), (1500, '#7fb52c', '#b6dc58', 20))):
        a, b = A3(lo), A3(hi)
        def put(x, y, i, r, a=a, b=b, L=L, k=lay_):
            q = leafpoly(x, y, L * (.75 + .5 * r.random()), L * .52, r.random() * 6.283); c = a + (b - a) * r.random() ** 1.2; c = c * (.86 + .30 * z[int(y) % N, int(x) % N]); p = (q * 16).astype(np.int32); cv2.fillPoly(im, [p], c.tolist(), cv2.LINE_AA, 4); cv2.fillPoly(H, [p], float(k + .6 * r.random()), cv2.LINE_AA, 4)
        scatter(N, n, 10 + lay_, put)
    rgb(im, 'hoang-duong', 84); nmap(cv2.GaussianBlur(H, (0, 0), 1.1), .55, 'hoang-duong-n', 82)
    p = Pen(1024, 128, 4); r = np.random.default_rng(3)
    for i in range(620):
        x = 1024 * r.random(); h = (26 + 62 * r.random() ** 1.6); y = 128 - h * r.random(); c = mixc(hexc('#4d7c1e'), hexc('#a8d24a'), r.random() * (.35 + .65 * (128 - y) / 90)); a = -math.pi / 2 + r.normal(0, .75)
        for d in (-1024, 0, 1024): leaf(p, x + d, y, 20 + 8 * r.random(), 10.5, a, c, n=6)
    a = np.asarray(p.done()).copy(); a[-10:, :, :3] = hexc('#4a761c'); a[-10:, :, 3] = 255; save(bleed(Image.fromarray(a, 'RGBA')), 'hoang-duong-mep')
def path():
    """washed aggregate, tan (1.2 m); round white and grey pebbles (1 m); dry sandy soil with bits of bark (2.4 m)"""
    N = 1024; im = np.zeros((N, N, 3), np.float32); im[:] = A3('#a48b70'); C = [A3(c) for c in ('#c2a88a', '#b3967a', '#927659', '#d3bea0', '#7f6a56', '#c79f84', '#a9a096')]
    def put(x, y, i, r): c = C[int(r.integers(len(C)))] * (.88 + .24 * r.random()); s = 1.6 + 3.6 * r.random() ** 2; cv2.ellipse(im, (int(x * 16), int(y * 16)), (int(s * 16), int(s * 11)), float(r.random() * 180), 0, 360, c.tolist(), -1, cv2.LINE_AA, 4)
    scatter(N, 26000, 21, put); g = noise(N, N, 300, 22, 4); im *= (.90 + .20 * g)[..., None]; rgb(im, 'da-rua', 82)
    im = np.zeros((N, N, 3), np.float32); im[:] = A3('#8a7f70'); H = np.zeros((N, N), np.float32); C = [A3(c) for c in ('#e2d2bd', '#d2c1aa', '#f0e8da', '#c3b29d', '#b3a08e', '#dac2a4', '#e9dac5')]
    for k in range(2):
        def put(x, y, i, r, k=k):
            c = C[int(r.integers(len(C)))] * (.88 + .10 * k + .10 * r.random()); s = 6.5 + 6.5 * r.random(); e = s * (.62 + .3 * r.random()); a = float(r.random() * 180); q = (int(x * 16), int(y * 16)); cv2.ellipse(im, q, (int(s * 16), int(e * 16)), a, 0, 360, (c * .72).tolist(), -1, cv2.LINE_AA, 4); cv2.ellipse(im, (q[0] - 14, q[1] - 16), (int(s * 13.2), int(e * 13.2)), a, 0, 360, c.tolist(), -1, cv2.LINE_AA, 4); cv2.ellipse(H, q, (int(s * 14), int(e * 14)), a, 0, 360, 1. + k + r.random(), -1, cv2.LINE_AA, 4)
        scatter(N, 4300, 23 + k, put)
    rgb(im, 'soi-trang', 82); nmap(cv2.GaussianBlur(H, (0, 0), 1.6), .9, 'soi-trang-n', 82)
    g, h, f = noise(N, N, 260, 25, 5), noise(N, N, 60, 26, 4), noise(N, N, 7, 27, 2); q = A3('#b7a78e') * (.66 + .34 * g + .16 * h + .16 * f)[..., None]; m = np.clip((noise(N, N, 180, 28, 4) - .52) * 7, 0, 1)[..., None]; q = q * (1 - .5 * m) + A3('#4b3b2c') * (.7 + .5 * f)[..., None] * .5 * m
    def put(x, y, i, r): c = [A3('#5b4633'), A3('#7c6348'), A3('#3b2d20'), A3('#cbbda4'), A3('#8a8f4a')][int(r.integers(5))]; cv2.fillPoly(q, [(leafpoly(x, y, 7 + 13 * r.random(), 3 + 4 * r.random(), r.random() * 6.283) * 16).astype(np.int32)], c.tolist(), cv2.LINE_AA, 4)
    q = np.ascontiguousarray(q.astype(np.float32)); scatter(N, 1500, 29, put); rgb(q, 'dat-kho', 82)
def pool():
    """the drained pool's paint (8 m): chalky blue in broad brushed bands, pale where it has worn, rust and dust where the last water stood; and a strip of its wall (4 m by .8)"""
    N = 1024; a, b, c = noise(N, N, 420, 31, 5), noise(N, N, 90, 32, 4), noise(N, N, 14, 33, 3); s = soft(34, N, 46, 5); t = np.clip(.40 * a + .28 * b + .20 * s + .12 * c, 0, 1); t = np.clip((t - .24) / .56, 0, 1); q = A3('#6aa6cf') + (A3('#9fcbe3') - A3('#6aa6cf')) * t[..., None]
    w = np.clip((noise(N, N, 130, 35, 5) - .60) * 6, 0, 1)[..., None]; q = q + (A3('#bcd8e6') - q) * w * .40; d = np.clip((noise(N, N, 330, 36, 5) - .62) * 6, 0, 1)[..., None]; q = q + (A3('#b2a79a') - q) * d * .34; k = np.clip((noise(N, N, 200, 37, 4) - .66) * 8, 0, 1)[..., None]; q = q + (A3('#5590c0') - q) * k * .4
    q *= (.965 + .07 * c)[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); r = np.random.default_rng(38)
    for i in range(3):
        x, y, a0 = r.random() * N, r.random() * N, r.random() * .5; P = [(x, y)]
        for j in range(26): a0 += r.normal(0, .18); x += 15 * math.cos(a0); y += 15 * math.sin(a0) * .4; P.append((x, y))
        for dx in (-N, 0, N):
            for dy in (-N, 0, N): cv2.polylines(q, [np.array([(u + dx, v + dy) for u, v in P], np.int32)], False, A3('#8a8478').tolist(), 1, cv2.LINE_AA)
    rgb(q, 'ho-can', 84)
    W, H = 1024, 204; a, b, c = noise(H, W, 160, 41, 5), noise(H, W, 40, 42, 4), noise(H, W, 9, 43, 2); st = cv2.resize(np.random.default_rng(44).random((3, 170)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); y = np.linspace(0, 1, H)[:, None]; t = np.clip(.45 * a + .25 * b + .30 * st + .30 * (1 - y) - .28, 0, 1); q = A3('#7fb6d4') + (A3('#c9dfe6') - A3('#7fb6d4')) * np.clip(t * 1.7, 0, 1)[..., None]; k = np.clip((noise(H, W, 90, 45, 4) - .60) * 8, 0, 1) * np.clip((y - .35) * 3, 0, 1); q = q + (A3('#4aa0cf') - q) * (k * .8)[..., None]; e = np.exp(-((y - .92) / .035) ** 2); q = q + (A3('#3f93c4') - q) * (e * .7)[..., None]; rgb(q * (.97 + .06 * c)[..., None], 'ho-thanh', 84)
def marble():
    """white marble with grey veins (2 m); red terrazzo, polished (1 m); travertine full of holes (1 m); sandstone cast (1.5 m); plaster (1 m)"""
    N = 1024; w = noise(N, N, 330, 51, 5); u = np.mgrid[:N, :N].astype(np.float32) / N; f = np.abs(np.sin((u[1] * 2 + u[0] * 1 + (w - .5) * 2.4) * math.pi)); v = np.exp(-(f / .10) ** 1.1); f2 = np.abs(np.sin((u[1] * 3 - u[0] * 4 + (noise(N, N, 160, 52, 5) - .5) * 2.6) * math.pi)); v2 = np.exp(-(f2 / .045) ** 1.); c = noise(N, N, 200, 53, 4); q = A3('#e4e1dc') * (.93 + .10 * c)[..., None]; q = q + (A3('#a9a9ac') - q) * (np.clip(v * .50 * (.3 + c) + v2 * .28 * c, 0, 1))[..., None]; m = np.clip((noise(N, N, 260, 54, 4) - .62) * 6, 0, 1)[..., None]; q = q + (A3('#cbb394') - q) * m * .38; rgb(q, 'cam-thach', 84)
    N = 512; q = np.zeros((N, N, 3), np.float32); q[:] = A3('#a8452c'); q *= (.93 + .12 * noise(N, N, 170, 55, 4))[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); C = [A3(x) for x in ('#b5563b', '#9a3b26', '#c07a5e', '#ad4d33', '#cfa88c', '#8f3522')]
    def put(x, y, i, r): cv2.fillPoly(q, [((np.array([x, y]) + (r.random((5, 2)) - .5) * (3.5 + 4 * r.random())) * 16).astype(np.int32)], (C[int(r.integers(len(C)) if r.random() < .7 else 0)]).tolist(), cv2.LINE_AA, 4)
    scatter(N, 2300, 56, put); rgb((cv2.GaussianBlur(q, (0, 0), .7) * [1.20, 1.16, 1.02]).clip(0, 244), 'nen-do', 82); f = cv2.GaussianBlur(q, (0, 0), .7); m_ = f.mean((0, 1)); f = m_ + (f - m_) * .45; rgb((f * [1.10, 1.72, 2.45] + [16, 6, 6]).clip(0, 236), 'nen-hong', 82)                 # (the sunk walk's floor: the same stuff, paler and more to pink: 0632, 0641)
    N = 512; g, e, w = noise(N, N, 200, 57, 5), noise(N, N, 6, 582, 2), noise(N, N, 60, 584, 4); y = soft(581, N, 60, 3.) * .5 + soft(585, N, 40, 8.) * .5; y = y[(np.arange(N)[:, None] + (noise(N, N, 130, 586, 4) * 60).astype(int)) % N, np.arange(N)[None]]; u = soft(58, N, 3.4, 1.5); h = np.clip((u - np.quantile(u, .93)) * 9, 0, 1); v = soft(583, N, 15, 5.); f = np.clip((v - np.quantile(v, .86)) * 7, 0, 1)      # (0608: a pale rough stone in layers, small pits along them, a few shallow hollows)
    q = A3('#d2c5b3') * (.74 + .22 * g + .16 * w + .22 * (y - .5) + .12 * (e - .5))[..., None]; q = q + (A3('#b9b2aa') - q) * (np.clip((w - .5) * 3, 0, 1) * .5)[..., None]; q = q * (1 - .42 * h - .20 * f)[..., None]; rgb(q, 'travertin', 84); nmap(-h * 1.6 - f * 2.2 + y * 3 + w * 4 + g * 2 + e * .5, .9, 'travertin-n', 82)
    g, c = noise(N, N, 260, 59, 5), noise(N, N, 5, 60, 2); rgb(A3('#ffffff') * (.90 + .10 * g + .05 * (c - .5))[..., None], 'vua', 84); nmap(cv2.GaussianBlur(noise(N, N, 9, 61, 3), (0, 0), .8) * 1.6, .7, 'vua-n', 84)
def keyband():
    """the running key of the floors' bands, four turns of it (1.135 m by .355): two dark lines that cross at the heart of every turn, white stones along them, a sandy row between; a dark line along each side"""
    W, H = 2048, 512; sx, sy = W / 20, H / 6.3; im = Image.new('RGB', (W, H), hexc('#cdbda6')); d = ImageDraw.Draw(im); P = []
    for i in range(-1, 5):
        X = i * 5 + 2.5
        for L in ([(0, 0), (0, -1), (2, -1), (2, 2), (6, 2), (6, 0), (5, 0)], [(0, 0), (-1, 0), (-1, -2), (3, -2), (3, 1), (5, 1), (5, 0)]): P += [((X + a) * sx, H / 2 + b * sy, (X + c) * sx, H / 2 + e * sy) for (a, b), (c, e) in zip(L, L[1:])]
    P += [(-9, H / 2 + e * 2.86 * sy, W + 9, H / 2 + e * 2.86 * sy) for e in (-1, 1)]
    for w, c in ((.335, '#ebe6da'), (.125, '#4d4a48')):
        for a, b, x, y in P: d.rectangle([min(a, x) - w * sx, min(b, y) - w * sy, max(a, x) + w * sx, max(b, y) + w * sy], fill=hexc(c))
    a = np.asarray(im.resize((1024, 256), Image.LANCZOS)).astype(np.float32); g = np.random.default_rng(71).random((37, 114)).astype(np.float32); yy, xx = np.mgrid[:256, :1024]; a *= (.86 + .22 * g[(yy / 7).astype(int), (xx / 9).astype(int)])[..., None]; j = ((xx % 9) == 0) | ((yy % 7) == 0); a[j] = a[j] * .72 + A3('#a39a8a') * .28; rgb(a, 'gach-hoi-van', 86)
def squares():
    """the two squares of white stones that lie in the walks' red fields in turn (1.24 m): a circle with a lozenge in it among fans and small boxes (0712); a lozenge about a square with a flower, scrolls in the corners (0645)"""
    L = hexc('#eee6d8') + (255,); K = hexc('#4d4a48') + (255,); T = lambda a, b, n=24: np.linspace(a, b, n); C = lambda x, y, R, a=0, b=2 * math.pi, n=60: [(x + R * math.cos(t), y + R * math.sin(t)) for t in T(a, b, n)]; box_ = lambda x, y, h: [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h), (x - h, y - h)]
    p = Pen(512, 512, 3); p.line(box_(256, 256, 247), L, 7); p.line(C(256, 256, 128), L, 12); p.line([(256, 144), (368, 256), (256, 368), (144, 256), (256, 144)], L, 8); p.poly([(256, 190), (274, 256), (256, 322), (238, 256)], L) if hasattr(p, 'poly') else p.line([(256, 196), (256, 316)], L, 14)
    for s in (-1, 1):
        for t in (-1, 1): x, y = 256 + s * 128, 256 + t * 128; p.line(box_(x, y, 36), L, 6); p.line([(x - 36, y - 36), (x + 36, y + 36)], L, 5); p.line([(x + 36, y - 36), (x - 36, y + 36)], L, 5); p.line(box_(x, y, 4), K, 6)
    for i in range(4):
        a = i * math.pi / 2; q = lambda u, v: (256 + u * math.cos(a) - v * math.sin(a), 256 + u * math.sin(a) + v * math.cos(a)); G = lambda u0, v0, R, n=24: [q(u0 + R * math.cos(t), v0 + R * math.sin(t)) for t in T(math.pi, 2 * math.pi, n)]
        p.line(G(0, 246, 122), L, 6); [p.line(G(e * 61, 246, 60), L, 5) for e in (-1, 1)]; [p.line(G(e, 246, 28), L, 4.5) for e in (-91, -31, 31, 91)]; p.line([q(-26, 194), q(0, 132), q(26, 194)], L, 5)
        p.line([q(-246 + 124 * math.cos(t), 246 - 124 * math.sin(t)) for t in T(0, math.pi / 2)], L, 6); [p.line([q(-246 + 62 + 62 * math.cos(t), 246 - 34 * math.sin(t)) for t in T(0, math.pi)], L, 5), p.line([q(-246 + 34 * math.sin(t), 246 - 62 - 62 * math.cos(t)) for t in T(0, math.pi)], L, 5)]; p.line([q(-198, 212), q(-158, 158), q(-212, 198)], L, 5)
    save(bleed(p.done()), 'o-san')
    p = Pen(512, 512, 3); p.line(box_(256, 256, 247), L, 7); O = [(256, 22), (490, 256), (256, 490), (22, 256), (256, 22)]; p.line(O, K, 24); p.line(O, L, 15); p.line(box_(256, 256, 112), L, 9); p.line(box_(256, 256, 92), L, 6)
    for i in range(4): a = i * math.pi / 2; q = lambda u, v: (256 + u * math.cos(a) - v * math.sin(a), 256 + u * math.sin(a) + v * math.cos(a)); p.line([q(-72, 132), q(72, 132), q(0, 204), q(-72, 132)], L, 10)
    for i in range(9): a = i * 2 * math.pi / 9; x, y = 256 + 56 * math.cos(a), 256 + 56 * math.sin(a); [p.line(C(x, y, R, n=20), L, 8) for R in (3, 9, 15)]
    p.line(C(256, 256, 34), K, 5); [p.line(C(256, 256, R), hexc('#b9aaa0') + (255,), 9) for R in (6, 14, 22, 29)]; [p.line([(256, 256), (256 + 29 * math.cos(t), 256 + 29 * math.sin(t))], K, 3) for t in np.arange(6) * math.pi / 3]
    for i in range(4):
        a = i * math.pi / 2; q = lambda u, v: (256 + u * math.cos(a) - v * math.sin(a), 256 + u * math.sin(a) + v * math.cos(a))
        for m in (0, 1):
            f = (lambda u, v: q(v, u)) if m else q; S = []
            for t in T(0, 1, 60): b = -1.2 + 7.2 * t; R = 60 * (1 - t) ** 1.25 + 5; S.append(f(-156 + 28 * t + R * math.cos(b), -204 + 10 * t + R * .55 * math.sin(b)))
            p.line(S, L, 5.5)
        p.line([q(-236, -236), q(-186, -186)], L, 5)
    save(bleed(p.done()), 'o-san-thoi')
def nets():
    """the thin wire over the terrace's railing (a cell of 76 mm, four by four); the crossed laths of the rose niches (.38 by .56 m)"""
    p = Pen(256, 256, 3); c = hexc('#3a322c') + (255,); [(p.line([(k * 64 + 32, -4), (k * 64 + 32, 260)], c, 3.8), p.line([(-4, k * 64 + 32), (260, k * 64 + 32)], c, 3.8)) for k in range(4)]; save(bleed(p.done()), 'luoi-sat')
    p = Pen(256, 256, 3); r = np.random.default_rng(5); [p.line([(x, 0), (x + s * 256, 256)], mixc(hexc('#6d655c'), hexc('#8d857a'), r.random()) + (255,), 13) for s in (-1, 1) for x in range(-256, 513, 128)]; save(bleed(p.done()), 'mat-cao')
def fan():
    """a fan palm's leaf: some thirty narrow blades from one point, grown together near it, split at their ends"""
    p = Pen(512, 512, 3); r = np.random.default_rng(12); cx, cy = 256, 372; n = 34; p.line([(cx, cy), (cx + 3, 512)], hexc('#6f7a4a') + (255,), 9); J = sorted(range(n), key=lambda i: -abs(i - n / 2))
    for i in J:
        a = math.radians(-128 + 256 * i / (n - 1)) + r.normal(0, .015); L = 236 * (1 - .20 * (abs(i - (n - 1) / 2) / (n / 2)) ** 2) * (.92 + .1 * r.random()); u = np.array([math.sin(a), -math.cos(a)]); v = np.array([u[1], -u[0]]); o = np.array([cx, cy]); w = 11.5; c = mixc(hexc('#4a6540'), hexc('#8ea672'), .15 + .75 * r.random()); K = [o, o + u * L * .46 + v * w, o + u * L * .80 + v * w * .55, o + u * L + v * 2, o + u * L * .84, o + u * L * .97 - v * 6, o + u * L * .78 - v * w * .55, o + u * L * .46 - v * w]; p.poly([tuple(q) for q in K], c + (255,)); p.line([tuple(o), tuple(o + u * L * .80)], mixc(c, hexc('#c5cf98'), .45) + (255,), 2.2)
    save(bleed(p.done()), 'la-quat')
def mosaic():
    """the round floor of triangles before the benches"""
    N = 1024; k = 3; S = N * k; im = Image.new('RGB', (S, S), hexc('#e0d6c6')); d = ImageDraw.Draw(im); c = S / 2; C1, C2 = hexc('#5b6470'), hexc('#e6d3b8'); R1, R0, n, m = .455 * S, .105 * S, 40, 13; d.ellipse([c - .497 * S] * 2 + [c + .497 * S] * 2, fill=C1); d.ellipse([c - R1] * 2 + [c + R1] * 2, fill=C2); q = (R0 / R1) ** (1 / m); at = lambda r, a: (c + r * math.cos(a), c + r * math.sin(a)); rr = np.random.default_rng(72)
    for j in range(m):
        ro, ri = R1 * q ** j, R1 * q ** (j + 1)
        for i in range(n): a = 2 * math.pi * (i + .5 * (j % 2)) / n; h = math.pi / n; t = rr.random() * .16; d.polygon([at(ro, a - h), at(ri, a), at(ro, a + h)] if False else [at(ri, a - h), at(ro, a), at(ri, a + h)], fill=mixc(C1, (255, 255, 255), t))
    d.ellipse([c - R0] * 2 + [c + R0] * 2, fill=C1); d.ellipse([c - R0 * .88] * 2 + [c + R0 * .88] * 2, fill=C2); d.ellipse([c - R0 * .70] * 2 + [c + R0 * .70] * 2, fill=C1); d.ellipse([c - R0 * .60] * 2 + [c + R0 * .60] * 2, fill=C2)
    for i in range(6): a = i * math.pi / 3 + .3; d.polygon([at(0, 0), at(R0 * .30, a - .42), at(R0 * .54, a), at(R0 * .30, a + .42)], fill=C1)
    a = np.asarray(im.resize((N, N), Image.LANCZOS)).astype(np.float32) * (.90 + .16 * noise(N, N, 200, 73, 5))[..., None]; rgb(a, 'san-tron', 88)
def swag(d, k, x0, x1, y, sag, r, leafy=(('#5c7040', '#8a9a58'), ('#3c5230', '#6a7c44'))):
    """a hanging garland of leaves and fruit between two pins"""
    n = 420
    for i in range(n):
        t = r.random(); u = 2 * t - 1; w = 1 - .72 * abs(u) ** 1.6; X = x0 + (x1 - x0) * t; Y = y + sag * (1 - u * u) + r.normal(0, 15 * w); c = leafy[i % 2]; a = r.random() * 6.283; q = leafpoly(X, Y, 24 * w + 8, 11, a, 6); d.polygon([(px * k, py * k) for px, py in q], fill=mixc(hexc(c[0]), hexc(c[1]), r.random()))
    for i in range(46): t = .12 + .76 * r.random(); u = 2 * t - 1; X = x0 + (x1 - x0) * t; Y = y + sag * (1 - u * u) + r.normal(0, 9); R = 5 + 5 * r.random(); d.ellipse([(X - R) * k, (Y - R) * k, (X + R) * k, (Y + R) * k], fill=mixc(hexc('#8a3a28'), hexc('#c9883a'), r.random()))
    for x, s in ((x0, -1), (x1, 1)): d.line([(x * k, (y - 6) * k), ((x + s * 16) * k, (y + 26) * k), ((x + s * 4) * k, (y + 60) * k)], fill=hexc('#a89a7c'), width=int(4 * k)); d.ellipse([(x - 7) * k, (y - 9) * k, (x + 7) * k, (y + 5) * k], fill=hexc('#c79a3c'))
def wall():
    """the walks' wall, one bay of 3.92 m by 3.92 (256 dots a metre): a yellow base with a running stem, white panels in red frames, a green band with a key, above it grey-green stones or a garland between painted yellow columns. In the manner of the walls of the first century BC; drawn anew here"""
    M = 1004 / 3.92; S = 1004; k = 2; Y = lambda m: (3.92 - m) * M
    def base(seed):
        im = Image.new('RGB', (S * k, S * k), hexc('#d9d5cb')); d = ImageDraw.Draw(im); R = lambda x0, y0, x1, y1, c: d.rectangle([x0 * k, y1 * k, x1 * k, y0 * k], fill=hexc(c)); r = np.random.default_rng(seed)
        R(0, Y(.0), S, Y(.73), '#c9922c'); R(0, Y(.02), S, Y(.08), '#8f5f22'); R(0, Y(.65), S, Y(.80), '#cc9a38')
        for i in range(56): x = (i + .5) * S / 56; d.ellipse([(x - 5.5) * k, Y(.77) * k, (x + 5.5) * k, Y(.685) * k], outline=hexc('#8a5a24'), width=3 * k // 2)
        [R(0, Y(q) + 1.5, S, Y(q) - 1.5, '#7f4a22') for q in (.65, .805, .13, .57)]
        x = np.linspace(0, S, 200); w = lambda x: Y(.35) + 22 * np.sin(x / S * 2 * math.pi * 2); d.line([(a * k, w(a) * k) for a in x], fill=hexc('#7d3f28'), width=4 * k)
        for i in range(8):                                                                          # the stem: a curl to each side in turn, small leaves, a flower at its heart
            x0 = (i + .5) * S / 8; z = 1 if i % 2 else -1; c0 = (x0 + 12, w(x0) + z * 30); P = [(c0[0] + (32 * (1 - t * .80)) * math.cos(t * 10.5 + (0 if z > 0 else math.pi)), c0[1] + (32 * (1 - t * .80)) * math.sin(t * 10.5 * z)) for t in np.linspace(0, 1, 48)]; d.line([(a * k, b * k) for a, b in P], fill=hexc('#7d3f28'), width=int(3.4 * k))
            for q in range(5): a = q * 1.2566 + .3; d.polygon([(px * k, py * k) for px, py in leafpoly(c0[0], c0[1], 22, 12, a, 6)], fill=mixc(hexc('#e2c8b4'), hexc('#7d3434'), .12 + .66 * (q % 2)))
            for q in range(7): X = x0 - 52 + 17 * q; d.polygon([(px * k, py * k) for px, py in leafpoly(X, w(X), 23, 10, (-1.1 if q % 2 else 1.1) + r.normal(0, .3), 6)], fill=mixc(hexc('#7d3a2c'), hexc('#a85c38'), r.random()))
        return im, d, R, r
    def panels(R, d, X, y0=.83, y1=2.10):
        for a, b in X: R(a, Y(y0), b, Y(y1), '#8a3d36'); R(a + 9, Y(y0) - 9, b - 9, Y(y1) + 9, '#ebe6da'); d.rectangle([(a + 17) * k, (Y(y1) + 17) * k, (b - 17) * k, (Y(y0) - 17) * k], outline=hexc('#b9ad97'), width=2 * k)
    def band(R, d, y0=2.14, y1=2.44):
        R(0, Y(y0), S, Y(y1), '#8fab90'); [R(0, Y(q) + 5, S, Y(q) - 5, '#c08f34') for q in (y0, y1)]; s = 6.4
        for i in range(19): x0 = i * S / 19 + 2; y = Y(y0) - 8 * s - 9; P = [(0, 7), (0, 1), (6, 1), (6, 5), (3, 5), (3, 3.2)]; d.line([((x0 + a * s) * k, (y + b * s) * k) for a, b in P], fill=hexc('#c6d5ba'), width=int(3.4 * k)); d.line([(x0 * k, (y + 7 * s) * k), ((x0 + S / 19) * k, (y + 7 * s) * k)], fill=hexc('#c6d5ba'), width=int(3.4 * k))
    def finish(im, name): a = np.asarray(im.resize((S, S), Image.LANCZOS)).astype(np.float32); g = noise(S, S, 260, 85, 5); f = noise(S, S, 12, 86, 3); a = a * (.915 + .10 * g + .05 * f)[..., None]; rgb(np.asarray(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS)), name, 86)
    im, d, R, r = base(81); panels(R, d, ((6, 250), (262, 336), (348, 656), (668, 742), (754, 998))); band(R, d); R(0, Y(2.46), S, Y(3.92), '#c3c5ba'); swag(d, k, 70, S - 70, Y(3.42), 118, r); R(0, Y(3.74), S, Y(3.92), '#c9a24e'); [R(0, Y(q) + 2, S, Y(q) - 2, '#8a5a24') for q in (3.74, 3.80)]; finish(im, 'tuong-hoa')
    im, d, R, r = base(82); panels(R, d, ((6, 150), (162, 226), (238, 342), (662, 766), (778, 842), (854, 998))); band(R, d); R(0, Y(2.46), S, Y(3.92), '#a88a5c')
    for j in range(5):
        for i in range(-1, 6): x = (i + .5 * (j % 2)) * S / 5; y0 = Y(2.47 + .255 * j); c = mixc(hexc('#86a18c'), hexc('#a0b59f'), r.random()); d.rectangle([(x + 3) * k, (y0 - .250 * M + 3) * k, (x + S / 5 - 3) * k, (y0 - 3) * k], fill=c); d.line([((x + 3) * k, (y0 - .250 * M + 4) * k), ((x + S / 5 - 3) * k, (y0 - .250 * M + 4) * k)], fill=hexc('#bccbb6'), width=2 * k)
    R(0, Y(3.74), S, Y(3.92), '#c9a24e'); [R(0, Y(q) + 2, S, Y(q) - 2, '#8a5a24') for q in (3.74, 3.80)]; finish(im, 'tuong-da')
    im, d, R, r = base(84); R(0, Y(.0), S, Y(1.02), '#4a2026'); [R(a, Y(.08), b, Y(.94), '#5b262c') for a, b in ((14, 240), (258, 490), (508, 740), (758, 990))]; R(0, Y(.98), S, Y(1.06), '#c79a4a'); R(0, Y(1.06), S, Y(2.14), '#dcd8cd'); [R(a - 1.5, Y(1.06), a + 1.5, Y(2.14), '#b9b09c') for a in (251, 502, 753)]; R(0, Y(2.14), S, Y(3.92), '#9fae97')
    for j in range(7):
        for i in range(-1, 5): x = (i + .5 * (j % 2)) * S / 4; y0 = Y(2.15 + .235 * j); c = mixc(hexc('#93ac98'), hexc('#abbfa8'), r.random()); d.rectangle([(x + 3) * k, (y0 - .230 * M + 3) * k, (x + S / 4 - 3) * k, (y0 - 3) * k], fill=c); d.rectangle([x * k, (y0 - .235 * M) * k, (x + S / 4) * k, y0 * k], outline=hexc('#b89a6a'), width=2 * k)
    R(0, Y(3.80), S, Y(3.92), '#c9a24e'); finish(im, 'tuong-hien')
    W, H = 128, 1024; im = Image.new('RGB', (W * 3, H * 3), hexc('#d9bd78')); d = ImageDraw.Draw(im); a = np.asarray(im).astype(np.float32); x = (np.arange(W * 3) + .5) / (W * 3) * 2 - 1; a *= (1.12 - .42 * np.abs(x + .22) ** 1.4)[None, :, None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = np.random.default_rng(83); P = [((64 + 26 * math.sin(t * 22)) * 3, (1000 - 940 * t) * 3) for t in np.linspace(0, 1, 220)]; d.line(P, fill=hexc('#8f6426'), width=9)
    for i in range(64): t = (i + .5) / 64; X, Yy = 64 + 26 * math.sin(t * 22), 1000 - 940 * t; d.polygon([(px * 3, py * 3) for px, py in leafpoly(X, Yy, 24, 11, (0 if i % 2 else math.pi) + r.normal(0, .4), 6)], fill=mixc(hexc('#8a6228'), hexc('#a87a34'), r.random()))
    for y in (20, 60, 984): d.rectangle([0, y * 3, W * 3, (y + 12) * 3], fill=hexc('#a5762c'))
    rgb(np.asarray(im.resize((W, H), Image.LANCZOS)), 'cot-ve', 86)
def roof():
    """the roofs' clay: eight round cover tiles .58 m apart and four courses (4.64 m by 1.52), each tile its own red, dark under every lap"""
    W, H = 1024, 648; q = np.zeros((H, W, 3), np.float32); r = np.random.default_rng(131); C = [A3(c) for c in ('#c2603f', '#b4533a', '#cf7450', '#a84a34', '#c96a4c', '#d58a66')]; nx, ny = 8, 4; w, h = W / nx, H / ny
    for j in range(ny):
        for i in range(nx):
            for k in range(2): a, b = (0, .40) if k == 0 else (.40, 1.); c = (A3('#c0634a') * .6 + C[int(r.integers(6))] * .4) * (.92 + .13 * r.random()) * (1. if k == 0 else .80); q[int(j * h):int((j + 1) * h), int((i + a) * w):int((i + b) * w)] = c
    y = (np.arange(H) % h) / h; x = (np.arange(W) % (w)) / w; q *= (1 - .55 * np.exp(-y / .05) + .12 * np.exp(-(1 - y) / .05))[:, None, None]; q *= (1 - .45 * np.exp(-np.minimum(np.abs(x - .41), np.minimum(np.abs(x - .99), x)) / .030))[None, :, None]; g, f = noise(H, W, 240, 132, 5), noise(H, W, 14, 133, 3); q *= (.80 + .28 * g + .14 * f)[..., None]; m = np.clip((noise(H, W, 90, 134, 4) - .62) * 6, 0, 1)[..., None]; q = q + (A3('#8d8a80') - q) * m * .25; rgb(q, 'ngoi-do', 84)
def ceiling():
    """a coffer's frame (egg and dart, gold on brown, .5 m a tile) and its gilded flower; a lattice of white marble for the windows (cut out)"""
    W, H = 512, 96; k = 3; im = Image.new('RGB', (W * k, H * k), hexc('#6e4632')); d = ImageDraw.Draw(im); n = 12
    for i in range(n): x = (i + .5) * W / n; d.ellipse([(x - 15) * k, 18 * k, (x + 15) * k, 84 * k], fill=hexc('#8a5c26')); d.ellipse([(x - 10) * k, 22 * k, (x + 10) * k, 74 * k], fill=hexc('#d6a548')); d.ellipse([(x - 5) * k, 28 * k, (x + 3) * k, 54 * k], fill=hexc('#eccb7c')); xx = (i + 1) * W / n; d.polygon([((xx - 4) * k, 14 * k), ((xx + 4) * k, 14 * k), (xx * k, 80 * k)], fill=hexc('#c08c36'))
    d.rectangle([0, 0, W * k, 10 * k], fill=hexc('#c99a44')); d.rectangle([0, 88 * k, W * k, 96 * k], fill=hexc('#b98a3c')); rgb(np.asarray(im.resize((W, H), Image.LANCZOS)), 'trung-luoi', 86)
    p = Pen(256, 256, 4)
    for q, (R, w, n_, c, v) in enumerate(((104, 30, 12, '#8a5a18', '#c99a44'), (74, 26, 10, '#a8761f', '#dcb055'), (44, 18, 8, '#c8963a', '#f0d28c'))):         # (a round one of many blunt petals: 0644)
        for i in range(n_): a = (i + .5 * (q % 2)) * 2 * math.pi / n_; x, y = 128 + R * .56 * math.cos(a), 128 + R * .56 * math.sin(a); u, v_ = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); K = [(x + R * .56 * math.cos(t) * u[0] + w * math.sin(t) * v_[0], y + R * .56 * math.cos(t) * u[1] + w * math.sin(t) * v_[1]) for t in np.linspace(0, 2 * math.pi, 26)]; p.poly(K, hexc(c)); p.line(K, mixc(hexc(c), (40, 22, 8), .55), 2.5); p.line([(128 + u[0] * R * .25, 128 + u[1] * R * .25), (128 + u[0] * R * .98, 128 + u[1] * R * .98)], hexc(v), 4)
    p.dot(128, 128, 17, hexc('#a06c1c')); p.dot(126, 126, 11, hexc('#f0cf80')); save(bleed(p.done()), 'hoa-tran')
    lattices()
def lattices():
    """the walks' windows are slabs of white marble cut through in three ways, that come round in turn (1.02 m by 2.04): squares with a cross in each (0579, 0594), rows of little arches (0596, 0712), scales (0594)"""
    c = hexc('#e6e1d6'); W, H = 256, 512; X0, X1, Y0, Y1 = 14, 242, 14, 498
    p = Pen(W, H, 3); p.line([(X0 - 6, Y0 - 6), (X1 + 6, Y0 - 6), (X1 + 6, Y1 + 6), (X0 - 6, Y1 + 6), (X0 - 6, Y0 - 6)], c, 18); nx, ny = 3, 6; a, b = (X1 - X0) / nx, (Y1 - Y0) / ny
    for i in range(nx + 1): p.line([(X0 + a * i, Y0), (X0 + a * i, Y1)], c, 13)
    for j in range(ny + 1): p.line([(X0, Y0 + b * j), (X1, Y0 + b * j)], c, 13)
    for i in range(nx):
        for j in range(ny): x, y = X0 + a * i, Y0 + b * j; p.line([(x, y), (x + a, y + b)], c, 13); p.line([(x + a, y), (x, y + b)], c, 13); p.dot(x + a / 2, y + b / 2, 13, c)
    save(bleed(p.done()), 'song-da')
    def slab(name, holes):
        k = 3; im = Image.new('L', (W * k, H * k), 255); d = ImageDraw.Draw(im); [d.polygon([(x * k, y * k) for x, y in h], fill=0) for h in holes]; A = np.asarray(im.resize((W, H), Image.LANCZOS)); save(bleed(np.dstack([np.full((H, W), v, np.uint8) for v in c] + [A])), name)
    a, b = 238 / 5, 494 / 6; slab('song-vom', [[(9 + a * (i + .5) + q * 13.5, 9 + b * j + v) for q, v in [(-1, 70), (1, 70), (1, 32), (.86, 24), (.55, 16), (0, 9), (-.55, 16), (-.86, 24), (-1, 32)]] for i in range(5) for j in range(6)])
    a, b = 238 / 4, 494 / 9; H_ = []
    for j in range(9):
        for i in range(-1, 5):
            x, y = 9 + a * (i + .5 + .5 * (j % 2)), 9 + b * (j + .5); h = [(x + q * 17, y + v) for q, v in [(0, -24), (.55, -17), (.92, -6), (1, 4), (.80, 13), (.42, 18), (0, 22), (-.42, 18), (-.80, 13), (-1, 4), (-.92, -6), (-.55, -17)]]; h = [(min(max(u, 12), 244), v) for u, v in h]; (max(u for u, _ in h) - min(u for u, _ in h) > 8) and H_.append(h)
    slab('song-vay', H_)
def trunk():
    """a date palm's trunk (1.6 m round by 1.0): the stubs of old fronds one over the other, grey-brown, fibre between"""
    W, H = 768, 480; k = 2; im = np.zeros((H * k, W * k, 3), np.float32); g = noise(H * k, W * k, 26, 91, 4); im[:] = A3('#4c3c2c')[None, None] * (.7 + .6 * g)[..., None]; D = np.zeros((H * k, W * k), np.float32); r = np.random.default_rng(92); nx, ny = 6, 5; im = np.ascontiguousarray(im)
    for j in range(ny - 1, -2, -1):
        for i in range(-1, nx + 1):
            x = ((i + .5 * (j % 2)) + .5) * W / nx; y = (j + .5) * H / ny; w = W / nx * .53; h = H / ny * .92; R = np.random.default_rng(((i % nx) * 31 + (j % ny) * 7) + 5); c = mixc(hexc('#8f7a60'), hexc('#b9a486'), R.random()); s = R.normal(0, 5); P = np.array([(x - w, y + h * .62), (x - w * .80, y - h * .10), (x - w * .30 + s, y - h * .58), (x + w * .30 + s, y - h * .60), (x + w * .80, y - h * .10), (x + w, y + h * .62), (x, y + h * .80)]); q = (P * k * 16).astype(np.int32)
            for dy in (0,): cv2.fillPoly(im, [q], [v * .74 for v in c], cv2.LINE_AA, 4); q2 = ((P * .86 + np.array([x, y + 4]) * .14) * k * 16).astype(np.int32); cv2.fillPoly(im, [q2], c, cv2.LINE_AA, 4); cv2.fillPoly(D, [q], 1. + (y / H) * .5, cv2.LINE_AA, 4)
            for _ in range(16): u = x - w * .8 + 1.6 * w * R.random(); v = y - h * .5 + h * 1.1 * R.random(); cv2.line(im, (int(u * k), int(v * k)), (int((u + R.normal(0, 5)) * k), int((v + 20 + 26 * R.random()) * k)), mixc(hexc('#6e5a44'), hexc('#cbb89a'), R.random()), k, cv2.LINE_AA)
            top = (P[2:4] * k).astype(int); cv2.line(im, tuple(int(v) for v in top[0]), tuple(int(v) for v in top[1]), hexc('#d6c6aa'), 3 * k, cv2.LINE_AA)
    a = np.asarray(Image.fromarray((im * (.84 + .3 * g)[..., None]).clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)); rgb(a, 'than-co', 84); nmap(cv2.resize(cv2.GaussianBlur(D * 6, (0, 0), 3), (W, H)), .7, 'than-co-n', 82)
def vine():
    """grape leaves: four kinds, 512 × 512 each — green, dark, young, and one turning yellow between its veins; and a bunch of grapes"""
    p = Pen(2048, 512, 2); r = np.random.default_rng(95)
    def grape(cx, cy, R, c, v, turn=0, edge=None):
        L = []; lobes = ((0, 1.0, .70), (1.02, .95, .66), (-1.02, .95, .66), (2.12, .82, .60), (-2.12, .82, .60)); a = np.linspace(-math.pi * .93, math.pi * .93, 150); rad = np.zeros_like(a)
        for t, q, w in lobes: rad = np.maximum(rad, q * np.exp(-((a - t) / w) ** 2 * .62))
        rad = np.maximum(rad, .74) * (1 + .070 * np.abs(((a * 12) % 2) - 1) - .035); P = [(cx + R * q * math.sin(t + turn), cy - R * q * math.cos(t + turn)) for t, q in zip(a, rad)]; p.poly([(cx, cy)] + P, c)
        if edge: p.poly([(cx, cy)] + [(cx + (x - cx) * .84, cy + (y - cy) * .84) for x, y in P], edge)
        for t, q, w in lobes:
            e = (cx + R * q * .92 * math.sin(t + turn), cy - R * q * .92 * math.cos(t + turn)); p.line([(cx, cy), e], v, 5)
            for f in (.3, .5, .7):
                for z in (-1, 1): b = (cx + (e[0] - cx) * f, cy + (e[1] - cy) * f); p.line([b, (b[0] + R * .27 * (1 - f * .5) * math.sin(t + turn + z * .8), b[1] - R * .27 * (1 - f * .5) * math.cos(t + turn + z * .8))], v, 2.6)
    grape(256, 290, 225, hexc('#73a93c'), hexc('#c0d892')); grape(768, 290, 225, hexc('#548c38'), hexc('#97bd72')); grape(1280, 290, 205, hexc('#aed655'), hexc('#e0efa4')); grape(1792, 290, 225, hexc('#c8a436'), hexc('#4a7a28'), edge=hexc('#9aa03a'))
    for i, c in enumerate(((256, '#4f7f2a'), (768, '#3a5a2a'), (1280, '#9ab84a'), (1792, '#8a7a3a'))): p.line([(c[0], 290), (c[0] + 6, 508)], hexc(c[1]), 7)
    save(bleed(p.done().resize((1024, 256), Image.LANCZOS)), 'la-nho')
def spray(p, r, cx, cy, n, L, C, W, H, lw=3, stem='#5a4a34', fan=.42, along=11, tip=0., up=-math.pi / 2, veins=True):
    """a twig that opens like a hand, leaves along its fingers"""
    for t in range(n):
        a = up + (t - (n - 1) / 2) * fan + r.normal(0, .08); K = L * (.82 + .3 * r.random()); P = [(cx + math.cos(a) * K * q * (1 + .1 * q), cy + math.sin(a) * K * q) for q in np.linspace(0, 1, 8)]; p.line(P, hexc(stem), lw)
        for q in np.linspace(.12, 1, along):
            i = min(6, int(q * 7)); f = q * 7 - i; X, Y = (P[i][m] + (P[i + 1][m] - P[i][m]) * f for m in (0, 1))
            for z in (-1, 1): c = mixc(hexc(C[0]), hexc(C[1]), r.random() ** 1.3); leaf(p, X, Y, H * (.8 + .4 * r.random()), W * (.85 + .3 * r.random()), a + z * (.45 + .5 * r.random()), c, mixc(c, (225, 235, 170), .4) if veins else None, n=9, side=r.random(), tip=tip)
def shrubs():
    """bay laurel (512), oleander with its pink heads (512), pomegranate (512), rose (512): twigs for the crowns"""
    r = np.random.default_rng(101); p = Pen(2560, 512, 2); spray(p, r, 256, 500, 7, 390, ('#38592a', '#92aa5a'), 24, 72, fan=.40, along=11); spray(p, r, 768, 504, 7, 345, ('#587734', '#a8bf66'), 13, 100, fan=.32, along=10, tip=.3); spray(p, r, 2304, 504, 8, 380, ('#567433', '#acc36a'), 13, 106, fan=.27, along=11, tip=.3)
    for x, y, R_, k0 in ((606, 226, 42, 20), (664, 122, 36, 17), (752, 84, 48, 28), (846, 168, 42, 20), (930, 236, 38, 17)):   # (its heads stand apart from one another, not in a row)
        for j in range(k0): a, q = r.random() * 6.283, r.random() ** .5 * R_; X, Y = x + q * math.cos(a), y + q * .8 * math.sin(a); c = mixc(hexc('#f293b0'), hexc('#ffe4ee'), r.random()); [p.dot(X + 8 * math.cos(b + j), Y + 8 * math.sin(b + j), 6.4, mixc(c, (190, 60, 90), .10 * (k_ % 2))) for k_, b in enumerate(np.arange(5) * 1.2566)]; p.dot(X, Y, 3, hexc('#c05a70'))
        for j in range(6): leaf(p, x + r.normal(0, R_ * .5), y + R_ * .7, 24, 6, -math.pi / 2 + r.normal(0, .5), hexc('#a8504e'), n=6)
    spray(p, r, 1280, 504, 7, 400, ('#6f9a2e', '#c8df68'), 15, 44, fan=.38, along=14, stem='#8a7a58'); [p.dot(1280 + r.normal(0, 120), 160 + 160 * r.random(), 17, hexc('#a83a2a')) for _ in range(3)]
    spray(p, r, 1792, 504, 6, 410, ('#4d7434', '#a6c274'), 24, 40, fan=.42, along=12, stem='#6a5638')
    save(bleed(p.done().resize((1280, 256), Image.LANCZOS)), 'canh-la')
def herbs():
    """low things in the beds, 512 × 512 each: ivy, silver-leaved santolina, lavender in flower, strap leaves (iris and agapanthus), a ground cover"""
    r = np.random.default_rng(111); p = Pen(2560, 512, 2)
    for i in range(330):
        a, q = r.random() * 6.283, r.random() ** .5; x, y = 256 + 232 * q * math.cos(a), 256 + 232 * q * math.sin(a); c = mixc(hexc('#1c3418'), hexc('#4f7436'), r.random() ** 1.4 * (1.1 - .5 * y / 512)); R = 27 + 12 * r.random(); t = r.random() * 6.283; P = [(x + R * w * math.cos(t + b), y + R * w * math.sin(t + b)) for b, w in ((0, 1.), (.5, .55), (1.1, .85), (1.9, .52), (2.7, .62), (3.6, .62), (4.4, .52), (5.2, .85), (5.8, .55))]; p.poly(P, c); [p.line([(x + R * .3 * math.cos(t + math.pi), y + R * .3 * math.sin(t + math.pi)), (x + R * .8 * math.cos(t + b), y + R * .8 * math.sin(t + b))], mixc(c, (200, 220, 170), .45), 1.6) for b in (0, 1.1, 5.2)]
    for i in range(300): a = -math.pi / 2 + r.normal(0, .62); L = 200 + 230 * r.random(); x0 = 768 + r.normal(0, 46); p.line([(x0, 508), (x0 + L * .5 * math.cos(a), 508 + L * .55 * math.sin(a)), (x0 + L * math.cos(a), 508 + L * math.sin(a))], mixc(hexc('#6e8468'), hexc('#cbd4c2'), r.random()), 4 + 3 * r.random())
    for i in range(150):
        a = -math.pi / 2 + r.normal(0, .38); L = 260 + 190 * r.random(); x0 = 1280 + r.normal(0, 50); e = (x0 + L * math.cos(a), 508 + L * math.sin(a)); p.line([(x0, 508), e], mixc(hexc('#5a7248'), hexc('#93a87a'), r.random()), 3.4)
        if i % 2: [p.dot(e[0] - math.cos(a) * 9 * j + r.normal(0, 3), e[1] - math.sin(a) * 9 * j, 6 - .35 * j, mixc(hexc('#6e5a9a'), hexc('#a99ac8'), r.random())) for j in range(8)]
    for i in range(70): a = -math.pi / 2 + r.normal(0, .52); L = 280 + 190 * r.random(); x0 = 1792 + r.normal(0, 40); t = np.linspace(0, 1, 10); b = r.normal(0, .5); X, Y = x0 + L * t * np.cos(a + b * t * t), 508 + L * t * np.sin(a + b * t * t); w = 9 * (1 - t ** 3) + .5; c = mixc(hexc('#3d6428'), hexc('#86a84a'), r.random()); p.poly([(x - q, y) for x, y, q in zip(X, Y, w)] + [(x + q, y) for x, y, q in zip(X[::-1], Y[::-1], w[::-1])], c)
    for i in range(420): a, q = r.random() * 6.283, r.random() ** .5; x, y = 2304 + 236 * q * math.cos(a), 256 + 236 * q * math.sin(a); leaf(p, x, y, 40 + 16 * r.random(), 26, r.random() * 6.283, mixc(hexc('#3c6424'), hexc('#8fb656'), r.random()), mixc(hexc('#8fb656'), (230, 240, 190), .3), n=8)
    save(bleed(p.done().resize((1280, 256), Image.LANCZOS)), 'cay-thap')
def far():
    """for what stands behind the walls: a loose mass of leaves, a pine's tufts, a sycamore's yellowing leaves (512 each), a date palm's frond (512 × 160); the dry hills' scrub (40 m a tile)"""
    r = np.random.default_rng(121); p = Pen(1536, 512, 2)
    blob = lambda c: (lambda b, t: (min(max(c[0] + b[0] + t[0], c[0] - 240), c[0] + 240), min(max(c[1] + b[1] + t[1], 14), 498)))([(-88, -62), (70, -84), (104, 40), (-30, 88), (-112, 54), (8, -8)][int(r.integers(6))], r.normal(0, 46, 2))
    for i in range(560): x, y = blob((256, 256)); leaf(p, x, y, 26 + 14 * r.random(), 11, r.random() * 6.283, mixc(hexc('#2b4424'), hexc('#6f8a4e'), r.random() * (1 - .5 * y / 512)), n=6)
    for i in range(118):
        x, y = blob((768, 256)); x = min(max(x, 768 - 212), 768 + 212); y = min(max(y, 44), 468); c = mixc(hexc('#1f3420'), hexc('#51694a'), r.random() * (1.1 - .5 * y / 512)); [p.line([(x, y), (x + 34 * math.cos(b), y + 34 * math.sin(b))], c, 2.6) for b in r.random(15) * 6.283]
    for i in range(300): x, y = blob((1280, 256)); c = mixc(hexc('#6a7a34'), hexc('#c39a48') if r.random() < .55 else hexc('#93a052'), r.random()); t = r.random() * 6.283; R = 17 + 9 * r.random(); p.poly([(x + R * w * math.cos(t + b), y + R * w * math.sin(t + b)) for b, w in ((0, 1.), (.6, .5), (1.2, .9), (2., .45), (3.14, .6), (4.3, .45), (5.1, .9), (5.7, .5))], c)
    save(bleed(p.done().resize((768, 256), Image.LANCZOS)), 'la-xa')
    p = Pen(1024, 320, 3); p.line([(2, 160), (1020, 160)], hexc('#b3b272'), 7)
    for i in range(74):
        t = i / 73; x = 30 + 960 * t; L = 152 * math.sin(math.pi * (.13 + .83 * t)) ** .5 * (1 - .26 * t)
        for z in (-1, 1): leaf(p, x + 5 * (z > 0), 160, L * (.88 + .2 * r.random()), 8.2, z * (1.02 - .52 * t) + r.normal(0, .035), mixc(hexc('#4d6a38'), hexc('#a3b872'), r.random()), n=6)
    save(bleed(p.done().resize((768, 240), Image.LANCZOS)), 'la-co')
    N = 512; g, h = noise(N, N, 170, 122, 5), noise(N, N, 20, 123, 3); q = A3('#83856c') * (.78 + .24 * g)[..., None]; q = np.ascontiguousarray(q.astype(np.float32))
    def put(x, y, i, r): c = A3('#4f5b46') + (A3('#757c5e') - A3('#4f5b46')) * r.random(); s = 4 + 7 * r.random(); cv2.ellipse(q, (int(x * 16), int(y * 16)), (int(s * 16), int(s * 13)), 0, 0, 360, c.tolist(), -1, cv2.LINE_AA, 4); cv2.ellipse(q, (int(x * 16 - s * 4), int(y * 16 - s * 4)), (int(s * 8), int(s * 6)), 0, 0, 360, (c * 1.25).tolist(), -1, cv2.LINE_AA, 4)
    scatter(N, 1500, 124, put); rgb(q * (.85 + .3 * h)[..., None], 'doi-bui', 80)
KIND = dict(  # a tree far off: where its crown begins (of its height), how wide at each height, how many heads and how big, its leaves (long, wide, how they lie), dark and light, its bark
 pine=dict(low=.24, wide=lambda q: math.sin(math.pi * (.16 + .76 * q)) ** .8 * .42, heads=52, size=(.050, .095), flat=.52, dab='tuft', n=270, col=('#0d180e', '#6d8a58'), bark='#5b4a3c', trunk=.020),
 euca=dict(low=.20, wide=lambda q: math.sin(math.pi * (.14 + .78 * q)) ** .7 * .36, heads=56, size=(.045, .088), flat=.80, dab='hang', n=460, col=('#101b0f', '#859868'), bark='#a2937f', trunk=.022),
 leaf=dict(low=.12, wide=lambda q: math.sqrt(max(0, 1 - (1.72 * q - .72) ** 2)) * .37, heads=62, size=(.055, .095), flat=.66, dab='oval', n=470, col=('#101a0c', '#768f55'), bark='#5b4d40', trunk=.026),
 stone=dict(low=.55, wide=lambda q: math.sqrt(max(0, 1 - q ** 2.4)) * .41, heads=66, size=(.050, .085), flat=.52, dab='tuft', n=270, col=('#0d180c', '#6a8a50'), bark='#6a5344', trunk=.024),
 syc=dict(low=.17, wide=lambda q: math.sin(math.pi * (.13 + .76 * q)) ** .7 * .41, heads=62, size=(.040, .082), flat=.72, dab='star', n=135, col=('#4d4a1f', '#cdbd72'), bark='#c4b9a6', trunk=.024, dry=.52),
 sparse=dict(low=.22, wide=lambda q: math.sin(math.pi * (.18 + .72 * q)) ** .6 * .34, heads=26, size=(.05, .075), flat=.9, dab='star', n=70, col=('#565a34', '#a59c5e'), bark='#c0b5a2', trunk=.017, dry=.5),
 cypress=dict(low=.02, wide=lambda q: (1 - q) ** .55 * .11 * min(1, q * 9 + .5), heads=60, size=(.045, .065), flat=1.5, dab='up', n=170, col=('#142214', '#4a6440'), bark='#5b4a3c', trunk=.012))
def painted(kind, seed, W=384, H=512, k=3):
    """a whole tree as it stands against the sky: its limbs, and leaf by leaf the heads at their ends, those behind first, lit from above"""
    K = KIND[kind]; r = np.random.default_rng(seed); im = np.zeros((H * k, W * k, 4), np.uint8); X = lambda u: (W / 2 + u * H) * k; Y = lambda v: (H - 3 - v * (H - 10)) * k; D, L, B = A3(K['col'][0]), A3(K['col'][1]), A3(K['bark']); heads = []
    for j in range(K['heads']):                                                                     # heads: over the crown, none on another's place
        for _ in range(60):
            q = r.random() ** .85; a = K['wide'](q) * (1. if W == 384 else W / H / .84); s = K['size'][0] + (K['size'][1] - K['size'][0]) * r.random(); u = (2 * r.random() - 1) * max(0, a - s * .6); z = (2 * r.random() - 1) * math.sqrt(max(0, a * a - u * u)); v = K['low'] + (1 - K['low'] - s * K['flat']) * q + s * K['flat'] * .3
            if all(((u - h[0]) ** 2 + (v - h[1]) ** 2 + (z - h[2]) ** 2) ** .5 > .52 * (s + h[3]) for h in heads): break
        heads.append((u, v, z, s))
    bend = r.normal(0, .02, 3); top = max(h[1] for h in heads); stem = lambda v: bend[0] * math.sin(v * 5) + bend[1] * v
    def limb(p, q, w0, w1, c, bow=.0):
        P = np.array([[p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + bow * math.sin(math.pi * t)] for t in np.linspace(0, 1, 9)])
        for i in range(8): cv2.line(im, (int(X(P[i][0])), int(Y(P[i][1]))), (int(X(P[i + 1][0])), int(Y(P[i + 1][1]))), (*[int(v) for v in c], 255), max(1, int((w0 + (w1 - w0) * i / 8) * H * k)), cv2.LINE_AA)
    def leafy(h):
        u, v, z, s = h; n = int(K['n'] * (s / .1) ** 2 * (W / 384) ** 2); d = r.normal(0, 1, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d *= ((.30 + .70 * r.random(n) ** .5) * (1 + .38 * np.sin(np.arctan2(d[:, 1], d[:, 0]) * 3 + r.random() * 6.3) * np.abs(d[:, 0])) * (1 + .5 * (r.random(n) < .10)))[:, None]; d = d[np.argsort(d[:, 2])]
        for a, b, c in d:
            x, y = X(u + a * s), Y(v + b * s * K['flat']); g = min(1, max(0, .26 + .50 * b + .12 * c + .20 * (v - K['low']) / (1 - K['low']) + .16 * z / .4 + r.normal(0, .15))); C = D + (L - D) * g
            if K.get('dry') and r.random() < K['dry']: C = C * .35 + A3('#a5803e') * .65 * (.55 + .5 * g)
            C = tuple(int(q) for q in C.clip(0, 255)) + (255,); e = r.random() * 6.283
            if K['dab'] == 'tuft': [cv2.line(im, (int(x), int(y)), (int(x + 7.5 * k * math.cos(t)), int(y + 7.5 * k * math.sin(t))), C, max(1, k // 2), cv2.LINE_AA) for t in -math.pi / 2 + r.normal(0, 1.0, 7)]
            elif K['dab'] in ('hang', 'up'): t = (math.pi / 2 if K['dab'] == 'hang' else -math.pi / 2) + r.normal(0, .42); cv2.fillPoly(im, [(leafpoly(x, y, 13 * k, 3.4 * k, t) * 16).astype(np.int32)], C, cv2.LINE_AA, 4)
            elif K['dab'] == 'oval': cv2.fillPoly(im, [(leafpoly(x, y, 9.5 * k, 5.0 * k, e) * 16).astype(np.int32)], C, cv2.LINE_AA, 4)
            else: q = np.array([(x + 6.6 * k * w * math.cos(e + t), y + 6.6 * k * w * math.sin(e + t)) for t, w in ((0, 1.), (.6, .5), (1.2, .95), (1.9, .45), (2.6, .7), (3.7, .7), (4.4, .45), (5.1, .95), (5.7, .5))]); cv2.fillPoly(im, [(q * 16).astype(np.int32)], C, cv2.LINE_AA, 4)
    heads.sort(key=lambda h: h[2]); m = sum(h[2] < -.02 for h in heads); [leafy(h) for h in heads[:m]]; V = np.linspace(0, max(.1, top - .06), 12)
    for i in range(11): f = i / 11; limb((stem(V[i]), V[i]), (stem(V[i + 1]), V[i + 1]), K['trunk'] * (1.35 - 1.1 * f), K['trunk'] * (1.25 - 1.1 * f), B * (.62 + .2 * r.random()))
    for h in heads: b = max(K['low'] * .8, h[1] - .5 * abs(h[0]) - .10); limb((stem(b), b), (h[0], h[1]), K['trunk'] * .42, K['trunk'] * .12, B * (.55 + .3 * r.random()), bow=.02)
    [leafy(h) for h in heads[m:]]; a = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); A = a[..., 3:]; a[..., :3] = np.where(A > 1, a[..., :3] * 255 / np.maximum(A, 1), 0); a[..., 3] = np.clip((a[..., 3] - 40) * 1.5, 0, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def datepalm(seed, W=384, H=512, k=3):
    """a tall date palm against the sky: a head of arching fronds, the oldest hanging brown"""
    r = np.random.default_rng(seed); im = np.zeros((H * k, W * k, 4), np.uint8); cx, cy = W / 2, H * .36; F = []; B = A3('#7d6a54')
    for i in range(60):
        a = i * 2.39996; f = i / 60; e = math.radians(80 - 112 * f ** 1.1 + r.normal(0, 6)); L = H * (.33 + .05 * r.random()); s = np.linspace(0, 1, 15); X = np.cos(e) * s * L; Y = np.sin(e) * s * L - (.05 + .40 * max(0, math.cos(e))) * L * s ** 2.4; F.append((math.sin(a) * math.cos(e), f, cx + X * math.cos(a), cy - Y))
    F.sort(key=lambda q: q[0]); trunk = [(cx + 5 * math.sin(t * 2.2), cy + (H - 4 - cy) * t) for t in np.linspace(0, 1, 40)]
    def draw(q):
        z, f, X, Y = q; old = f > .84; c0, c1 = (A3('#5a4a30'), A3('#a08656')) if old else (A3('#18260f'), A3('#73894c')); g = min(1, max(0, .62 - .55 * f + .22 * z + r.normal(0, .06)))
        for i in range(len(X) - 1): cv2.line(im, (int(X[i] * k), int(Y[i] * k)), (int(X[i + 1] * k), int(Y[i + 1] * k)), (*[int(v) for v in (A3('#a9a86c') if not old else c1) * (.6 + .4 * g)], 255), max(1, int(1.6 * k * (1 - i / 16))), cv2.LINE_AA)
        for i in np.linspace(1.5, len(X) - 1.02, 46):
            j = int(i); t = i - j; x, y = X[j] + (X[j + 1] - X[j]) * t, Y[j] + (Y[j + 1] - Y[j]) * t; d = math.atan2(Y[j + 1] - Y[j], X[j + 1] - X[j]); M = 23 * math.sin(math.pi * min(.97, .16 + .80 * i / len(X))) ** .6
            for s in (-1, 1): b = d + s * (.42 + .22 * r.random()); c = c0 + (c1 - c0) * min(1, max(0, g + r.normal(0, .10))); cv2.line(im, (int(x * k), int(y * k)), (int((x + M * math.cos(b)) * k), int((y + M * math.sin(b) + 5) * k)), (*[int(v) for v in c], 255), max(1, int(.9 * k)), cv2.LINE_AA)
    m = sum(q[0] < 0 for q in F); [draw(q) for q in F[:m]]
    for i, (x, y) in enumerate(trunk): w = 9.5 + 3.5 * (i < 5) + r.normal(0, .5); cv2.ellipse(im, (int(x * k), int(y * k)), (int(w * k), int(7 * k)), 0, 0, 360, (*[int(v) for v in B * (.62 + .5 * r.random())], 255), -1, cv2.LINE_AA)
    for i in range(46):                                                             # the stalks its dates hung on, orange, close about the heart (0578)
        a, L = r.random() * 6.283, H * (.07 + .07 * r.random()); x0, y0 = cx + r.normal(0, 4), cy - 6 + r.normal(0, 4); cv2.line(im, (int(x0 * k), int(y0 * k)), (int((x0 + L * math.cos(a)) * k), int((y0 + L * abs(math.sin(a)) * .8 - 8) * k)), (*[int(v) for v in A3('#c9742c') * (.7 + .4 * r.random())], 255), int(1.4 * k), cv2.LINE_AA)
    [draw(q) for q in F[m:]]; a = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); A = a[..., 3:]; a[..., :3] = np.where(A > 1, a[..., :3] * 255 / np.maximum(A, 1), 0); a[..., 3] = np.clip((a[..., 3] - 40) * 1.5, 0, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
STAND = ('pine', 'euca', 'leaf', 'stone', 'syc', 'sparse', 'cypress', 'palm')
def sycs():
    """the sycamores over the drive, nearer than the rest and so drawn larger: two in leaf, half of it brown that dry August, and a tall thin one (0631, 0640, 0641)"""
    W, H = 640, 960; im = Image.new('RGBA', (W * 3, H)); [im.paste(painted(q, 700 + 11 * i, W, H, 2), (W * i, 0)) for i, q in enumerate(('syc', 'syc', 'sparse'))]; save(bleed(im), 'cay-thu', 80)
def marbles():
    """the bench of the south walk: grey marble clouded with mauve, rose marble; fine veins, some brown in them (2 m a tile)"""
    N = 1024
    for name, sd, A, B, V, W in (('cam-thach-xam', 60, '#c3bdc4', '#8f878f', '#6f676e', '#d8d3d6'), ('cam-thach-hong', 66, '#d9b9ac', '#b58f86', '#a77f74', '#ecdccf')):
        a, b = noise(N, N, 260, sd, 6), noise(N, N, 90, sd + 1, 5); t = np.clip((a * .7 + b * .3 - .28) / .46, 0, 1)[..., None]; im = A3(A) * t + A3(B) * (1 - t); c = np.abs(noise(N, N, 330, sd + 2, 6) - .5); v = np.clip(1 - c / .010, 0, 1) * np.clip(noise(N, N, 160, sd + 3, 3) * 1.6 - .5, 0, 1); im = im * (1 - .55 * v[..., None]) + A3(V) * .55 * v[..., None]
        c = np.abs(noise(N, N, 210, sd + 4, 5) - .5); v = np.clip(1 - c / .007, 0, 1) * np.clip(noise(N, N, 120, sd + 5, 3) * 1.8 - .7, 0, 1); im = im * (1 - .7 * v[..., None]) + A3(W) * .7 * v[..., None]; q = np.clip(noise(N, N, 130, sd + 6, 5) * 2.4 - 1.55, 0, 1)[..., None]; im = im * (1 - .5 * q) + A3('#8d7350') * .5 * q; rgb(im, name, 80)
def trees():
    """eight trees, each whole, side by side (384 × 512 each): what stands beyond the walls is looked at from forty metres and more"""
    W, H = 384, 512; im = Image.new('RGBA', (W * 8, H)); [im.paste(datepalm(5) if q == 'palm' else painted(q, 300 + 7 * i), (W * i, 0)) for i, q in enumerate(STAND)]
    a = np.asarray(im).astype(np.float32).copy(); n = W * 3; a[:, :n, :3] = np.clip(a[:, :n, :3] * [1.24, 1.16, 1.12] + [14, 12, 10], 0, 255); a[:, 5 * W:6 * W, :3] *= [.84, .80, .70]; im = Image.fromarray(a.astype(np.uint8), 'RGBA')          # (the wood on the hill in his pictures is a pale olive in the haze of the sea, no deep green: 0579, 0633, 0646)
    save(bleed(im.resize((W * 8 * 3 // 4, H * 3 // 4), Image.LANCZOS)), 'cay-xa', 84)
def bark():
    """a young tree's smooth grey bark, .36 m round by .72 up: faint rings, scars, a little lichen (0650)"""
    W, H = 256, 512; a, b, c = noise(H, W, 90, 341, 4), noise(H, W, 22, 342, 3), noise(H, W, 6, 343, 2); y = np.arange(H, dtype=np.float32)[:, None]; k = np.random.default_rng(344); q = A3('#b4aca0') * (.80 + .22 * a + .16 * b + .08 * c)[..., None]
    for i in range(26): t = k.random() * H; w = 1.2 + 1.8 * k.random(); d = np.minimum(np.abs(y - t + 5 * (a - .5)), H - np.abs(y - t)); q *= (1 - .22 * k.random() * np.exp(-(d / w) ** 2))[..., None]
    m = np.clip((noise(H, W, 40, 345, 4) - .62) * 6, 0, 1)[..., None]; q = q + (A3('#cfcabc') - q) * m * .6; rgb(np.ascontiguousarray(q.astype(np.float32)), 'vo-cay', 80)
def flags():
    """the drive's grey flags of all shapes, their dark joints (4 m a tile), and a wall of rough buff stones (2.4 m): 0631"""
    def cells(N, k, seed, lloyd=2, sy=1.):
        r = np.random.default_rng(seed); P = r.random((k, 2)) * N; yy, xx = np.mgrid[0:N:4, 0:N:4]; q = np.stack([xx.ravel(), yy.ravel()], 1).astype(np.float32)
        near = lambda P, q: (lambda D: (np.argpartition(D, 1, axis=1)[:, :2], np.partition(D, 1, axis=1)[:, :2]))(np.sqrt(((((q[:, None, 0] - P[None, :, 0] + N / 2) % N - N / 2)) ** 2 + (((q[:, None, 1] - P[None, :, 1] + N / 2) % N - N / 2) * sy) ** 2)))
        for _ in range(lloyd):
            i = np.argmin(np.sqrt(((((q[:, None, 0] - P[None, :, 0] + N / 2) % N - N / 2)) ** 2 + (((q[:, None, 1] - P[None, :, 1] + N / 2) % N - N / 2) * sy) ** 2)), 1); P = np.array([(P[c] + (((q[i == c] - P[c] + N / 2) % N) - N / 2).mean(0)) % N if (i == c).any() else P[c] for c in range(k)])
        out = np.zeros((N, N), int); edge = np.zeros((N, N), np.float32); yy, xx = np.mgrid[0:N, 0:N]; q = np.stack([xx.ravel(), yy.ravel()], 1).astype(np.float32)
        for a in range(0, len(q), 65536):
            D = np.sqrt(((((q[a:a + 65536, None, 0] - P[None, :, 0] + N / 2) % N - N / 2)) ** 2 + (((q[a:a + 65536, None, 1] - P[None, :, 1] + N / 2) % N - N / 2) * sy) ** 2)); s = np.sort(D, 1)[:, :2]; out.ravel()[a:a + 65536] = D.argmin(1); edge.ravel()[a:a + 65536] = s[:, 1] - s[:, 0]
        return out, edge, r
    for name, N, k, seed, sy, C, J, w in (('da-phien', 768, 105, 361, 1., ('#96979b', '#8b8c91', '#a0a0a2', '#83858b', '#9a968f'), '#4e4d4c', 7.), ('da-hoc', 512, 60, 362, 1.7, ('#c9a878', '#b8946a', '#d5bb8e', '#a88862', '#bfae92'), '#7a6248', 9.)):
        i, e, r = cells(N, k, seed, 2, sy); c = np.array([A3(C[int(r.integers(len(C)))]) * (.90 + .18 * r.random()) for _ in range(k)], np.float32)[i]; t = np.clip(e / w, 0, 1)[..., None]; q = A3(J) * (1 - t) + c * t; q *= (.90 + .14 * noise(N, N, 90, seed + 5, 4) + .08 * noise(N, N, 9, seed + 6, 2))[..., None]; rgb(np.ascontiguousarray(q.astype(np.float32)), name, 82)
ALL = (box, path, pool, marble, marbles, keyband, squares, nets, fan, mosaic, wall, roof, ceiling, trunk, bark, flags, vine, shrubs, herbs, far, sycs, trees)
if __name__ == '__main__':
    to(sys.argv[1]); only = sys.argv[2].split(',') if len(sys.argv) > 2 else None; [f() for f in ALL if only is None or f.__name__ in only]; print(sum(os.path.getsize(f'{pen.OUT}/{f}') for f in os.listdir(pen.OUT)) // 1024, 'KB', len(os.listdir(pen.OUT)))
