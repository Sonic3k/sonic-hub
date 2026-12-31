"""The pictures the park wears, drawn here from nothing: worn grass with clover in it, cement walks, the pale concrete of the tables, stained plaster, half-round tiles, palm bark, the fig's grey skin, sand, the bank over the beach. python3 tex.py <folder>"""
import sys, os, math, importlib.util, numpy as np, cv2; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '../../south-bay/data/att')]
import pen; from pen import *
_s = importlib.util.spec_from_file_location('hilltex', os.path.join(HERE, '../../griffith-observatory/data/tex.py')); HT = importlib.util.module_from_spec(_s); _s.loader.exec_module(HT); A3, scatter, soft = HT.A3, HT.scatter, HT.soft
def grass():
    """the lawn from standing height, 2 m a tile: short coarse blades every way, thin straw, white clover heads, a few leaves (IMG_7873, 7875)"""
    N = 1280; im = np.zeros((N, N, 3), np.float32); im[:] = A3('#333f16'); a, b = A3('#4a6722'), A3('#b3c655'); z, y_ = noise(N, N, 330, 61, 4), noise(N, N, 80, 62, 3)
    def put(x, y, i, r):
        t = r.random(); c = a + (b - a) * (t * .75 + .25 * z[int(y) % N, int(x) % N]); c = A3('#cdb877') * (.66 + .4 * r.random()) if r.random() < .24 * (.3 + 1.7 * y_[int(y) % N, int(x) % N]) else c; L = 9 + 15 * r.random(); th = r.random() * 6.283; cv2.line(im, (int(x * 8), int(y * 8)), (int((x + L * math.cos(th)) * 8), int((y + L * math.sin(th)) * 8)), c.tolist(), 1 if r.random() < .55 else 2, cv2.LINE_AA, 3)
    scatter(N, 30000, 63, put)
    def clover(x, y, i, r): c = A3('#e4e2d2') * (.75 + .25 * r.random()); cv2.circle(im, (int(x * 8), int(y * 8)), int((1.7 + 1.5 * r.random()) * 8), c.tolist(), -1, cv2.LINE_AA, 3)
    scatter(N, 150, 64, clover); im *= (.86 + .28 * z)[..., None]; rgb(im, 'co', 80)
def mulch():
    """under the fig: brown leaves on bare earth, 2 m"""
    N = 1024; g, f = noise(N, N, 300, 81, 5), noise(N, N, 5, 83, 2); q = A3('#6d5743') * (.70 + .34 * g + .14 * f)[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); C = [A3(h) for h in ('#8a6a48', '#a5835a', '#5a4431', '#c2a679', '#74583d', '#8f7a5c')]
    def put(x, y, i, r): c = C[int(r.integers(6))] * (.75 + .4 * r.random()); a = r.random() * 180; L = 9 + 11 * r.random(); cv2.ellipse(q, (int(x), int(y)), (int(L), int(L * .42)), a, 0, 360, c.tolist(), -1, cv2.LINE_AA); t = math.radians(a); cv2.line(q, (int(x - L * math.cos(t)), int(y - L * math.sin(t))), (int(x + L * math.cos(t)), int(y + L * math.sin(t))), (c * .7).tolist(), 1, cv2.LINE_AA)
    scatter(N, 2600, 84, put); rgb(q, 'la-kho', 78)
def worn():
    """where the lawn is worn: straw lying on bare earth, and the bare earth under the pruned tree, each with a ragged edge that lets the grass through (IMG_7873, 7875, 7876)"""
    from PIL import Image
    N = 768; yy, xx = np.mgrid[0:N, 0:N] / (N - 1) * 2 - 1; d = np.hypot(xx, yy)
    for name, base, C, n, seed in (('rom', '#a08c66', ('#cdb98a', '#b39c6c', '#8c7750', '#ddcc9f', '#7f7a48'), 9500, 301), ('dat-tran', '#6d5e50', ('#8a7763', '#5a4c40', '#94826c', '#4d4238', '#7a6b4d'), 3600, 305)):
        g, h, f = noise(N, N, 260, seed, 5), noise(N, N, 60, seed + 1, 4), noise(N, N, 5, seed + 2, 2); q = A3(base) * (.70 + .30 * g + .16 * h + .14 * f)[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); K = [A3(c) for c in C]
        def put(x, y, i, r): a = r.random() * 6.28; L = 4 + 11 * r.random(); cv2.line(q, (int(x * 8), int(y * 8)), (int((x + L * math.cos(a)) * 8), int((y + L * math.sin(a)) * 8)), (K[int(r.integers(5))] * (.75 + .4 * r.random())).tolist(), 1 if r.random() < .7 else 2, cv2.LINE_AA, 3)
        scatter(N, n, seed + 3, put); e = 1.02 - d + .85 * (g - .5) + .55 * (h - .5); A_ = np.clip(e * 2.1, 0, 1) * np.clip((f + .35 * h - .62 + e * 1.4) * 4, 0, 1) * np.clip((1 - d) * 8, 0, 1); Image.fromarray(np.dstack([q.clip(0, 255), A_ * 255]).astype(np.uint8)).save(f'{pen.OUT}/{name}.webp', quality=78, method=6, exact=True, alpha_quality=60)
def verge():
    """the strip down to the lower road and the bank over the sand: straw, bare earth, grey-green mats (4 m)"""
    N = 1024
    for name, base, n, seed in (('ria', '#a39067', 9000, 91), ('bo', '#9a8a68', 5200, 95)):
        g, h, f = noise(N, N, 330, seed, 5), noise(N, N, 60, seed + 1, 4), noise(N, N, 5, seed + 2, 2); q = A3(base) * (.66 + .34 * g + .18 * h + .14 * f)[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); C = [A3(k) for k in (('#c8b887', '#8b7a50', '#6f7a45', '#b5a571') if name == 'ria' else ('#6b7550', '#7f8a62', '#8b7a55', '#5b6646'))]
        def put(x, y, i, r):
            c = C[int(r.integers(4))] * (.75 + .4 * r.random()); a = r.random() * 6.28
            if name == 'ria' or r.random() < .4: L = 7 + 13 * r.random(); cv2.line(q, (int(x), int(y)), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), c.tolist(), 1, cv2.LINE_AA)
            elif h[int(y) % N, int(x) % N] > .46: s = 4 + 9 * r.random(); cv2.circle(q, (int(x * 8), int(y * 8)), int(s * 8), (c * .8).tolist(), -1, cv2.LINE_AA, 3); cv2.circle(q, (int((x - 1) * 8), int((y - 2) * 8)), int(s * 5), c.tolist(), -1, cv2.LINE_AA, 3)
        scatter(N, n, seed + 3, put); rgb(q, name, 78)
def cast():
    """the tables' concrete: warm cream, fine grit, soft stains (1.2 m); the walks' slabs a tone greyer"""
    N = 768
    for name, c, st, gr in (('be-tong', '#d8cfb9', .10, .10), ('san', '#b9b1a4', .16, .13)): g, h, f, k = noise(N, N, 330, 101, 5), noise(N, N, 60, 102, 4), noise(N, N, 3, 103, 2), noise(N, N, 9, 104, 2); q = A3(c) * (.93 + st * (g - .5) + .07 * (h - .5) + gr * (f - .5) + .05 * (k - .5))[..., None]; b = np.clip((noise(N, N, 210, 105, 4) - .60) * 5, 0, 1)[..., None]; rgb(q * (1 - .10 * b * np.array([.7, 1., 1.3])), name, 82)
def plaster():
    """old plaster: cream, uneven by the trowel, grey runs from the top (4 m wide, 4 m high)"""
    N = 1024; g, h, f = noise(N, N, 420, 111, 5), noise(N, N, 90, 112, 4), noise(N, N, 7, 113, 3); s = soft(114, N, 5, 190); t = soft(115, N, 16, 260); q = A3('#e2d3b2') * (.93 + .07 * g + .05 * (h - .5) + .05 * (f - .5))[..., None]; d = (.20 * np.clip((s - .55) * 3, 0, 1) + .12 * np.clip((t - .5) * 3, 0, 1))[..., None]; rgb(q * (1 - d * np.array([.75, .85, 1.])), 'vua', 82)
def tiles():
    """half-round tiles seen from outside, 2 m by 2 m: rows run up, each a little askew, moss and soot between"""
    N = 1024; q = np.zeros((N, N, 3), np.float32); n, m = 9, 5; r = np.random.default_rng(121); x = (np.arange(N) + .5) / N * n; y = (np.arange(N) + .5) / N * m; u = np.abs((x % 1) - .5) * 2; C = [A3(k) for k in ('#a8593c', '#b96a47', '#96503a', '#c27d58', '#8a4a37', '#ad6a4a')]
    for i in range(n):
        for j in range(m):
            c = C[int(r.integers(6))] * (.82 + .3 * r.random()); o = r.random() * .10; yy = (y + o) % m; X = (np.floor(x) == i); Yk = (np.floor(yy) == j); v = yy % 1; pan = u > .74; sh = np.where(pan, .42 + .16 * (1 - u), .60 + .52 * np.sqrt(np.clip(1 - (u / .80) ** 2, 0, 1))); ed = np.clip(v / .06, 0, 1) * .45 + .55; q[np.ix_(Yk, X)] = (c[None, None] * sh[X][None, :, None] * ed[Yk][:, None, None])
    g, f = noise(N, N, 200, 122, 4), noise(N, N, 5, 123, 2); q *= (.82 + .24 * g + .16 * (f - .5))[..., None]; q = q * (1 - .25 * np.clip((noise(N, N, 130, 124, 4) - .55) * 5, 0, 1))[..., None]; rgb(q[::-1], 'ngoi', 82)
def barks():
    """a fan palm's trunk: grey-brown, pocked, blotched paler, its old rings hardly to be seen (IMG_7877; once round, 1.6 m high); a date palm's leaf-feet, in lozenges; the smooth grey skin of a fig and of the wind-bent trees, folded along the limb (.9 m)"""
    N = 512; g, h, f = noise(N, N, 170, 131, 5), noise(N, N, 34, 130, 4), noise(N, N, 4, 132, 2); s = soft(139, N, 2.2, 46); y = np.arange(N) / N; ring = np.zeros((N, N)); r = np.random.default_rng(133)
    for k in range(26): c = (k + r.random() * .5) / 26; d = np.abs((y[:, None] - c + .016 * (noise(N, N, 170, 134 + k % 5, 3) - .5) * 2 + .5) % 1 - .5); ring = np.maximum(ring, np.clip(1 - d / .007, 0, 1) * (.4 + .6 * r.random()))
    q = A3('#8f877e') * (.78 + .26 * g + .22 * (h - .5) + .16 * (f - .5))[..., None] * (1 - .13 * ring * (.4 + h) - .20 * np.clip((s - .60) * 4, 0, 1))[..., None]; p = np.clip((h - .60) * 5, 0, 1)[..., None]; q = q * (1 - .35 * p) + A3('#aba49b') * .35 * p; q = np.ascontiguousarray(q.astype(np.float32))
    for k in range(300): x, y_, w, l = r.random() * N, r.random() * N, .8 + 1.3 * r.random(), 2.0 + 5 * r.random(); c = (A3('#8f877e') * (.42 + .30 * r.random())).tolist(); [cv2.ellipse(q, (int(x + i), int(y_ + j)), (max(1, int(w)), max(1, int(l))), 0, 0, 360, c, -1, cv2.LINE_AA) for i in (0, -N) for j in (0, -N)]
    rgb(q, 'than-co', 80)
    q = np.zeros((N, N, 3), np.float32); q[:] = A3('#4a3a2c'); n = 6
    for j in range(-1, n * 2 + 2):
        for i in range(-1, n + 1): cx, cy = (i + .5 * (j % 2) + .5) * N / n, (j + .5) * N / n / 2; w, hh = N / n * .50, N / n * .33; c = A3('#8a7356') * (.7 + .5 * r.random()); P_ = np.array([(cx - w, cy + hh * .3), (cx, cy - hh), (cx + w, cy + hh * .3), (cx, cy + hh)], np.int32); cv2.fillPoly(q, [P_], c.tolist(), cv2.LINE_AA); cv2.polylines(q, [P_], True, (c * .45).tolist(), 3, cv2.LINE_AA)
    rgb(q * (.8 + .4 * noise(N, N, 9, 141, 3))[..., None], 'than-cha-la', 82)
    g, h, f = noise(N, N, 200, 142, 5), noise(N, N, 60, 143, 4), noise(N, N, 5, 144, 2); s, t = soft(145, N, 5, 110), soft(146, N, 2, 60); q = A3('#cfc4b6') * (.84 + .22 * g + .10 * (h - .5) + .07 * (f - .5))[..., None] * (1 - .10 * np.clip((s - .52) * 3, 0, 1) - .06 * np.clip((t - .56) * 4, 0, 1) - .10 * np.clip((noise(N, N, 90, 147, 4) - .56) * 5, 0, 1))[..., None]; p = np.clip((s - .60) * 4, 0, 1)[..., None] * 0 + np.clip((.40 - s) * 4, 0, 1)[..., None]; rgb(q * (1 - .2 * p) + A3('#e6dccf') * .2 * p, 'than-xam', 82)
def cream():
    """the little house's plaster and the far houses': cream, even, the trowel hardly seen (3 m)"""
    N = 512; g, h, f = noise(N, N, 200, 181, 5), noise(N, N, 50, 182, 4), noise(N, N, 5, 183, 2); rgb(A3('#e6d2ae') * (.93 + .07 * g + .05 * (h - .5) + .05 * (f - .5))[..., None], 'vua-min', 80)
def rubber():
    """the children's soft floor: crumbs of two blues; the other of green and grey (1.5 m)"""
    N = 512
    for name, a, b, s in (('cao-su', '#4f6f86', '#2f4a63', 151), ('cao-su-2', '#56706b', '#3a514e', 154)): f, g = noise(N, N, 5, s, 2), noise(N, N, 160, s + 1, 4); q = A3(a) * f[..., None] + A3(b) * (1 - f[..., None]); rgb(q * (.86 + .26 * g)[..., None], name, 78)
def sand():
    N = 768; g, h, f = noise(N, N, 330, 161, 5), noise(N, N, 50, 162, 4), noise(N, N, 3, 163, 2); rgb(A3('#c9b795') * (.84 + .16 * g + .14 * (h - .5) + .12 * (f - .5))[..., None], 'cat', 78)
def grate_():
    """a cast grate in four plates: slots in rings round the hole for the trunk, ribs across them (1.84 m; IMG_7869)"""
    N = 640; k = N / 1.84; p = Pen(N, N, 3, hexc('#1b1512') + (255,)); c, d = hexc('#66503f'), hexc('#503e31'); m = N / 2
    for i, r_ in enumerate(np.arange(.215, 1.32, .046)): t = np.linspace(0, 6.2832, 120); p.line([(m + r_ * k * math.cos(a), m + r_ * k * math.sin(a)) for a in t], c if i % 2 else mixc(c, d, .4), .027 * k)
    for q in range(12): a = q * math.pi / 6 + .26; p.line([(m + .19 * k * math.cos(a), m + .19 * k * math.sin(a)), (m + 1.32 * k * math.cos(a), m + 1.32 * k * math.sin(a))], c, .040 * k)
    for s in ((0, m, N, m), (m, 0, m, N)): p.line([(s[0], s[1]), (s[2], s[3])], c, .060 * k); p.line([(s[0], s[1]), (s[2], s[3])], hexc('#1b1512'), .010 * k)
    p.line([(5, 5), (N - 5, 5), (N - 5, N - 5), (5, N - 5), (5, 5)], c, .040 * k); p.dot(m, m, .185 * k, c); p.dot(m, m, .160 * k, hexc('#1c1612')); save(p.done().convert('RGB'), 'luoi-gang', 84)
    N = 256; p = Pen(N, N, 3, (0, 0, 0, 0)); p.dot(128, 128, 126, hexc('#3b3733')); p.dot(128, 128, 112, hexc('#4c4741')); [p.line([(x, 0), (x + 256 * s, 256)], hexc('#3a3632'), 2.2) for s in (1, -1) for x in range(-256, 520, 17)]; [p.line([(128 + r_ * math.cos(a), 128 + r_ * math.sin(a)) for a in np.linspace(0, 6.284, 60)], hexc('#2f2b28'), 5) for r_ in (113, 126)]; q = np.asarray(p.done().convert('RGBA')).copy(); yy, xx = np.mgrid[0:N, 0:N]; q[..., 3] = np.where(np.hypot(xx - 127.5, yy - 127.5) < 126, 255, 0); from PIL import Image; save(Image.fromarray(q), 'nap-gang', 84)
def fronts():
    """houses far round the park: pale plaster with rows of windows and balconies, 12 m by 9 m (three storeys, four bays)"""
    W, H = 768, 576; p = Pen(W, H, 2, hexc('#ddd2bd') + (255,)); r = np.random.default_rng(171); bw, sh = W / 4, H / 3
    for i in range(4):
        for j in range(3):
            x, y = i * bw, j * sh; dk = mixc(hexc('#2e3a44'), hexc('#6a7a86'), r.random() ** 1.5)
            if i % 2 == 0: p.poly([(x + 14, y + 26), (x + bw - 14, y + 26), (x + bw - 14, y + sh - 12), (x + 14, y + sh - 12)], hexc('#6f665a')); p.poly([(x + 24, y + 40), (x + bw - 24, y + 40), (x + bw - 24, y + sh - 14), (x + 24, y + sh - 14)], dk); p.line([(x + bw / 2, y + 40), (x + bw / 2, y + sh - 14)], hexc('#cfc8ba'), 4); [p.line([(x + 14 + k * 9, y + sh * .60), (x + 14 + k * 9, y + sh - 12)], hexc('#e9e4d8'), 2.2) for k in range(int((bw - 28) / 9) + 1)]; p.line([(x + 12, y + sh * .60), (x + bw - 12, y + sh * .60)], hexc('#efeae0'), 5)
            else: p.poly([(x + 40, y + 52), (x + bw - 40, y + 52), (x + bw - 40, y + 132), (x + 40, y + 132)], hexc('#f3efe6')); p.poly([(x + 46, y + 58), (x + bw - 46, y + 58), (x + bw - 46, y + 126), (x + 46, y + 126)], dk); p.line([(x + bw / 2, y + 58), (x + bw / 2, y + 126)], hexc('#e6e1d6'), 4)
        for j in range(3): p.line([(0, j * sh + 4), (W, j * sh + 4)], hexc('#c5b9a2'), 5)
    im = np.asarray(p.done().convert('RGB')).astype(np.float32); rgb(im * (.94 + .10 * noise(H, W, 180, 172, 4))[..., None], 'mat-nha', 82)
def shops():
    """low buildings: a plain wall with a dark band of glass under a fascia, a storey to three metres (12 m by 9)"""
    W, H = 512, 384; p = Pen(W, H, 2, hexc('#dcd6ca') + (255,)); r = np.random.default_rng(191); sh = H / 3
    for j in range(3):
        y = j * sh; p.poly([(0, y + 30), (W, y + 30), (W, y + 78), (0, y + 78)], hexc('#39434a')); p.line([(0, y + 24), (W, y + 24)], hexc('#b9b2a4'), 9); [p.line([(x, y + 30), (x, y + 78)], hexc('#cfc9bc'), 4) for x in range(21, W, 43)]
        for k in range(4): x = r.random() * W; p.poly([(x, y + 80), (x + 26, y + 80), (x + 26, y + sh - 2), (x, y + sh - 2)], hexc('#5a5f60'))
    im = np.asarray(p.done().convert('RGB')).astype(np.float32); rgb(im * (.94 + .10 * noise(H, W, 180, 192, 4))[..., None], 'mat-quan', 80)
def boughs():
    """the streets' own boughs (places/south-bay/world/woods.webp), the whole sheet upright"""
    from PIL import Image
    a = np.asarray(Image.open(os.path.join(HERE, '../../south-bay/world/woods.webp')).convert('RGBA'))[::-1]; a = a[:, :a.shape[1] * 2 // 3]; Image.fromarray(a).save(f'{pen.OUT}/canh.webp', quality=82, method=6, exact=True, alpha_quality=70)
def tufts():
    """the crowns' own leaves, four sheets of a metre or so, two by two: leaves stand in tufts at the twigs' ends, light on top of each, dark under it, air between them (IMG_7873, 7875): the New Zealand trees' grey-green ones white beneath; the old fig's, long, dark and shining, rust beneath; round green ones; the small dark ones of the junipers"""
    N, S = 512, 3; M = N * S; out = np.zeros((2 * N, 2 * N, 4), np.uint8); K = [dict(n=46, r=.098, k=36, l=.050, w=.46, lo='#1f281c', hi='#93a084', un='#b9bca8', pu=.16, seed=201), dict(n=26, r=.128, k=18, l=.112, w=.42, lo='#141c10', hi='#5f7443', un='#7a5b36', pu=.13, seed=211), dict(n=34, r=.112, k=28, l=.074, w=.60, lo='#1d2a12', hi='#8aa455', un='#a5b377', pu=.10, seed=221), dict(n=50, r=.092, k=48, l=.042, w=.36, lo='#10160f', hi='#56664a', un='#3b3a2a', pu=.10, seed=231)]
    for c, q in enumerate(K):
        r = np.random.default_rng(q['seed']); im = np.zeros((M, M, 4), np.uint8); lo, hi, un = A3(q['lo']), A3(q['hi']), A3(q['un']); P_ = []; t = 0
        while len(P_) < q['n'] and t < 9000:
            t += 1; a, d = r.random() * 6.283, r.random() ** .5 * .385; p = np.array([.5 + d * math.cos(a), .5 + d * math.sin(a) * 1.02]); g = q['r'] * (.78 + .44 * r.random())
            if all(np.hypot(*(p - k[0])) > (g + k[1]) * .62 for k in P_): P_.append((p, g))
        foot = np.array([.5, .985]); X = lambda p: (int(p[0] * M * 16), int(p[1] * M * 16))
        for p, g in P_:                                                                       # the twigs, dark, from the foot to each tuft
            m = foot * .45 + p * .55 + [r.normal(0, .03), .04]; T = np.linspace(0, 1, 9)[:, None]; B = (1 - T) ** 2 * foot + 2 * T * (1 - T) * m + T ** 2 * p; cv2.polylines(im, [np.array([X(v) for v in B], np.int32)], False, (*(A3('#5b4e42') * (.6 + .4 * r.random())).tolist(), 255), int(3.2 * S * .7), cv2.LINE_AA, 4)
        for z in np.argsort([k[0][1] + r.normal(0, .12) for k in P_]):
            p, g = P_[z]; tone = .74 + .42 * r.random(); L = []
            for i in range(q['k']): a, d = i * 2.39996 + r.random() * .5, g * ((i + .5) / q['k']) ** .5; L.append((np.array([math.cos(a) * d, math.sin(a) * d * .86 - .012 * (1 - d / g)]), a, d / g, r.random(), r.random()))
            for o, a, f, u, v in sorted(L, key=lambda e: -e[2] + .25 * e[3]):
                up = -o[1] / g; b = float(np.clip(.46 + .50 * up + .22 * (1 - f) + .26 * (u - .5), 0, 1)); col = (lo + (hi - lo) * b) * tone; col = un * (.55 + .5 * b) * tone if v < q['pu'] else col; l = q['l'] * (.75 + .5 * u); a2 = a + .5 * (v - .5); e = np.array([math.cos(a2), math.sin(a2)]); s_ = np.array([-e[1], e[0]]); w = l * q['w'] * (.45 + .55 * v); l *= .50 + .50 * f; c0 = p + o * .52; V = [c0 + e * l * h + s_ * w * .5 * k for h, k in ((-.10, 0), (.12, .62), (.38, 1), (.66, .78), (.90, .22), (1., 0), (.90, -.22), (.66, -.78), (.38, -1), (.12, -.62))]; cv2.fillPoly(im, [np.array([X(k) for k in V], np.int32)], (*np.clip(col, 0, 255).tolist(), 255), cv2.LINE_AA, 4); cv2.line(im, X(c0), X(c0 + e * l * .86), (*np.clip(col * 1.16 + 5, 0, 255).tolist(), 255), S, cv2.LINE_AA, 4)
        a_ = im[..., 3:].astype(np.float32) / 255; rgb_ = im[..., :3].astype(np.float32) * a_; A_ = cv2.resize(a_, (N, N), interpolation=cv2.INTER_AREA)[..., None]; C_ = cv2.resize(rgb_, (N, N), interpolation=cv2.INTER_AREA); col = C_ / np.maximum(A_, 1e-3); ok = A_[..., 0] > .35; acc, w = np.where(ok[..., None], col, 0), ok.astype(np.float32); res = acc.copy(); done = ok.copy()
        for g in (2, 5, 12, 30, 90):
            x, y = cv2.GaussianBlur(acc, (0, 0), g), cv2.GaussianBlur(w, (0, 0), g); m = ~done & (y > 1e-3); res[m] = (x / np.maximum(y, 1e-6)[..., None])[m]; done |= m
        out[(c // 2) * N:(c // 2 + 1) * N, (c % 2) * N:(c % 2 + 1) * N] = np.dstack([res.clip(0, 255), A_ * 255]).astype(np.uint8); print('cover %.2f' % (A_ > .5).mean())
    from PIL import Image
    Image.fromarray(out).save(f'{pen.OUT}/la.webp', quality=84, method=6, exact=True, alpha_quality=80)
def net():
    HT.pen.OUT = pen.OUT; HT.mesh(); os.path.exists(f'{pen.OUT}/luoi-den.webp') and os.remove(f'{pen.OUT}/luoi-den.webp')
def walks():
    HT.pen.OUT = pen.OUT; HT.paving()
if __name__ == '__main__':
    pen.to(sys.argv[1]); only = sys.argv[2:]
    for f in (grass, mulch, worn, verge, cast, plaster, cream, tiles, barks, rubber, sand, grate_, fronts, shops, boughs, tufts, net, walks):
        if not only or f.__name__ in only: f(); print(f.__name__, flush=True)
