"""The pictures the hill's place wears, drawn here from nothing: white cement with its joints, the running key and the teeth of the cornice as its walls have them, bronze lattices, copper in panels, grass, paving, asphalt, chain-link. python3 tex.py <folder>"""
import sys, os, math, numpy as np, cv2; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '../../south-bay/data/att')]
import pen; from pen import *
A3 = lambda h: np.array(hexc(h), float)
def scatter(N, n, seed, draw):
    r = np.random.default_rng(seed); X = r.random((n, 2)) * N
    for i, (x, y) in enumerate(X):
        q = int(r.integers(1 << 30))
        for dx in (0, N, -N):
            for dy in (0, N, -N):
                if -40 < x + dx < N + 40 and -40 < y + dy < N + 40: draw(x + dx, y + dy, i, np.random.default_rng(q))
def soft(seed, N, sx, sy):
    q = int(3 * max(sx, sy)); a = np.pad(np.random.default_rng(seed).random((N, N)).astype(np.float32), q, mode='wrap'); a = cv2.GaussianBlur(a, (0, 0), sigmaX=sx, sigmaY=sy)[q:-q, q:-q]; return (a - a.min()) / np.ptp(a)
def cement(N, seed, streak=.018):
    """white cement paint: clouds of a hand's breadth, thin grey runs down it, a grain"""
    g, h, f = noise(N, N, N * .42, seed, 4), noise(N, N, N * .1, seed + 1, 3), noise(N, N, 4, seed + 2, 2); s = soft(seed + 3, N, 3.5, N * .16); return (.955 + .045 * g + .022 * (h - .5) + .020 * (f - .5) - streak * np.clip((s - .62) * 3, 0, 1))[..., None]
def walls():
    N = 512; rgb(A3('#ffffff') * cement(N, 1), 'tuong', 84)
    # four courses: a joint is a slot some 5 cm high, all of it in the shade of its upper lip (1583, 1585), its lower lip a little brighter
    N = 1024; q = A3('#ffffff') * cement(N, 5); y = np.arange(N); k = N / 4; w = .046 / .54 * k; o = np.ones(N, np.float32)
    for j in range(4):
        d = (y - (j + .5) * k); o = np.where(abs(d) < w / 2, np.clip(.34 + .14 * (d + w / 2) / w, 0, 1), o); o = np.where((d >= w / 2) & (d < w / 2 + 3), 1.03, o); o = np.where((d < -w / 2) & (d > -w / 2 - 3), .97, o)
    o = cv2.GaussianBlur(o[:, None], (1, 5), .8)[:, 0]; run = 1 - .022 * np.clip((soft(9, N, 5, 60) - .55) * 3, 0, 1); rgb(q * o[:, None, None] * run[..., None], 'tuong-ranh', 86)
def flutes():
    """the head over a window: nine flat bands with hollows between them (1583, 1585). 1.25 by .33 m"""
    W, H = 512, 136; o = np.ones((H, W), np.float32); k = W / 9
    for i in range(9): a, b = int((i + .5) * k + .30 * k), int((i + 1.5) * k - .30 * k); x = np.arange(a, b); o[:, np.clip(x, 0, W - 1)] = .74 + .10 * np.sin((x - a) / max(1, b - a) * math.pi); o[:, max(0, min(W - 1, a)):min(W, a + 3)] = .52; o[:, max(0, b - 2):min(W, b)] = 1.0
    o[:5] = .70; rgb(A3('#ffffff') * cv2.GaussianBlur(o, (0, 0), .8)[..., None], 'mang', 88)
def key():
    """the running key, one turn of it (.385 by .37 m), as a line some 2.4 cm wide cut into the wall: along the top and the foot, and in every turn two hooks that reach into one another, one from above, one from below"""
    N = 512; H = np.zeros((N, N), np.float32); w = .066
    def cut(x0, y0, x1, y1):
        for d in (-1, 0, 1): a, b = int(round((x0 + d) * N)), int(round((x1 + d) * N)); a, b = max(0, a), min(N, b); H[int(max(0, y0) * N):int(min(1, y1) * N), a:b] = 1 if b > a else H[int(max(0, y0) * N):int(min(1, y1) * N), a:b]
    cut(0, 0, 1, w); cut(0, 1 - w, .97, 1); cut(-w / 2, 0, w / 2, .665); cut(-.35, .665 - w, w / 2, .665); cut(.335 - w / 2, .285, .335 + w / 2, 1); cut(.335 - w / 2, .285, .71, .285 + w)
    b = cv2.GaussianBlur(np.pad(H, 20, mode='wrap'), (0, 0), 1.1)[20:-20, 20:-20]; low = np.clip(b - np.roll(b, -9, 0), 0, 1); o = 1 - .52 * b + .20 * np.clip(b - np.roll(b, 14, 0), 0, 1) * 0 + .16 * low + .05 * np.clip(np.roll(b, 4, 0) - b, 0, 1); rgb(A3('#ffffff') * (cement(N, 12, .02) * o[..., None]), 'khoa', 90)
def teeth():
    """the cornice's band, one step of it (.556 by .15 m): a plain block, then a sunk piece with four small teeth"""
    W, H = 512, 138; o = np.ones((H, W), np.float32); a = int(W * .54); o[:, a:] = .62; o[: int(H * .30), a:] = .50
    for i in range(4): x = a + int((i + .22) * (W - a) / 4); o[int(H * .30): int(H * .86), x: x + int((W - a) / 4 * .56)] = .95; o[int(H * .86): int(H * .95), x: x + int((W - a) / 4 * .56)] = .46
    o[-5:, :] *= .80; o[:4, :] = .90; o[:, a: a + 5] = .55; rgb(A3('#ffffff') * cv2.GaussianBlur(o, (0, 0), .9)[..., None], 'rang', 88)
def lattice():
    """a tall window (1583, 1585): bronze painted a pale grey-green. Two stout uprights part it in three; in the middle two rows of cells, one to each side, six high: a frame with a heavy head and foot, a small ring on it, two thin rods across at a third and two thirds of its height; over them a smooth band. Behind it glass with pale blinds. 1.25 by 3.12 m"""
    W, H = 640, 1600; p = Pen(W, H, 2, hexc('#4b565e') + (255,)); r = np.random.default_rng(3); C = lambda k: mixc(hexc('#a9b6a2'), hexc('#c9d3c1') if k > 0 else hexc('#55614f'), min(1, abs(k))); X = W / 1.25; f = lambda v: v * X
    box = lambda x0, y0, x1, y1, c: p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c)
    top, foot = f(.40), H - f(.075); n = 6; ch = (foot - top) / n; cols = [f(v) for v in (.158, .492, .758, 1.092)]; cw, rh = f(.192), ch * .80
    for i in range(n):                                                                # what the glass shows: blinds, a pale wall
        for x in cols:
            if r.random() < .5: w, h = f(.025 + .045 * r.random()), ch * (.25 + .3 * r.random()); x_ = x + f(.05) * (r.random() - .5); y_ = top + i * ch + ch * (.35 + .2 * r.random()); box(x_ - w / 2, y_, x_ + w / 2, y_ + h, mixc(hexc('#66727c'), hexc('#a4acb3'), r.random()))
        box(0, top + i * ch + ch * .02, W, top + i * ch + ch * .12, mixc(hexc('#39434a'), hexc('#8a959c'), .5 * r.random()))
    def frame(x0, y0, x1, y1):
        box(x0 + 4, y0 + 5, x1 + 5, y1 + 6, hexc('#333d40')) if 0 else None; w = f(.024); hd, ft = f(.078), f(.060)
        for q, c in (((x0, y0, x1, y0 + hd), .15), ((x0, y1 - ft, x1, y1), .05), ((x0, y0, x0 + w, y1), .20), ((x1 - w, y0, x1, y1), -.10)): box(*q, C(c))
        box(x0, y0, x1, y0 + f(.007), C(.7)); box(x0 + w, y0 + hd * .55, x1 - w, y0 + hd * .55 + f(.006), C(-.7)); box(x0 + w, y0 + hd, x1 - w, y0 + hd + f(.016), hexc('#2f393d')); box(x0 + w, y1 - ft * .5, x1 - w, y1 - ft * .5 + f(.006), C(-.6)); box(x1, y0 + 4, x1 + f(.006), y1 + 4, hexc('#39444a')); box(x0 + 4, y1, x1 + f(.006), y1 + f(.007), hexc('#39444a'))
    ring = lambda x, y, k: [p.line([(x + math.cos(a) * f(.036), y - k * abs(math.sin(a)) * f(.034)), (x + math.cos(a + .35) * f(.036), y - k * abs(math.sin(a + .35)) * f(.034))], C(.25), int(f(.014))) for a in np.arange(0, 3.1, .35)] + [box(x - f(.052), y - f(.006) * (k > 0), x + f(.052), y + f(.008), C(.1)), p.dot(x, y - k * f(.022), f(.011), C(-.3))]
    for i in range(n):
        y0 = top + i * ch + ch * .155; y1 = y0 + rh
        for x in cols: ring(x, y0 - f(.004), 1); frame(x - cw / 2, y0, x + cw / 2, y1)
        for v in (.32, .70): y = y0 + rh * v; box(0, y, W, y + f(.017), C(.45)); box(0, y + f(.017), W, y + f(.022), hexc('#3a454b'))
    for x in cols: ring(x, foot - f(.002), 1)
    for x in (f(.052), f(.262), f(.388), f(.862), f(.988), f(1.198)): box(x - f(.007), top, x + f(.007), foot, C(.10))
    for x in (f(.325), f(.925)): w = f(.070); box(x - w / 2, top, x + w / 2, H, C(.05)); box(x - w / 2, top, x - w / 2 + f(.010), H, C(.55)); box(x + w / 2 - f(.016), top, x + w / 2, H, C(-.45)); box(x + w / 2, top, x + w / 2 + f(.010), foot, hexc('#36414a'))
    box(0, 0, f(.022), H, C(-.35)); box(W - f(.022), 0, W, H, C(-.1)); box(0, foot, W, H, C(.0)); box(0, foot, W, foot + f(.010), C(.6)); box(0, H - f(.020), W, H, C(-.5))
    box(0, 0, W, top, C(.0)); box(0, 0, W, f(.085), C(-.50))
    for i in range(6): x = f(.02 + i * .21); box(x, f(.085), x + f(.105), f(.118), C(-.50))          # (the shade of the small blocks under the wall's edge)
    box(0, f(.315), W, f(.323), C(-.65)); box(0, top - f(.010), W, top, C(-.55)); box(0, f(.325), W, top - f(.012), C(.22))
    for x in (f(.325), f(.925)): box(x - f(.018), f(.10), x + f(.018), f(.31), C(.18)); box(x + f(.018), f(.10), x + f(.024), f(.31), C(-.55)); p.dot(x, f(.118), f(.026), C(.30)); p.dot(x, f(.118), f(.010), C(-.35))
    a = np.asarray(p.done().convert('RGB')).astype(np.float32); a *= (.92 + .13 * noise(H, W, 120, 31, 4))[..., None]; rgb(a, 'luoi-cua', 86)
def copper():
    """a sheet of the great dome's copper (.86 by 2.4 m): gone brown and grey, a standing seam at its side, a lap at its foot, dents; the side domes' skin (1 m): laps every half metre, brown under green"""
    W, H = 256, 720; g, h = noise(H, W, 150, 41, 4), noise(H, W, 28, 42, 3); q = A3('#aca294') * (.80 + .30 * g + .10 * (h - .5))[..., None]; s = soft(43, 720, 4, 120)[:, :W]; q = q + (A3('#9aa08c') - q) * np.clip((s - .60) * 1.6, 0, .35)[..., None]; q = np.ascontiguousarray(q.astype(np.float32)); q[:, :9] *= .40; q[:, 9:22] = q[:, 9:22] * .3 + A3('#d2cbbb') * .7; q[:, 22:30] *= .60; q[-20:, :] *= .45; q[-30:-20, :] = q[-30:-20, :] * .6 + A3('#c9c2b2') * .415; q[:4, :] *= .75
    for x in (40, 128, 214): cv2.circle(q, (x, H - 16), 2, A3('#4c473f').tolist(), -1, cv2.LINE_AA)
    rgb(q, 'dong-tam', 86)
    N = 512; g, h, f = noise(N, N, 210, 45, 4), noise(N, N, 46, 46, 4), noise(N, N, 5, 47, 2); t = np.clip(.62 * g + .30 * h + .10 * f + .05, 0, 1); q = A3('#4d4a3e') + (A3('#77836e') - A3('#4d4a3e')) * np.clip((t - .10) * .9, 0, 1)[..., None]; q *= (.95 + .10 * f)[..., None]
    q *= .74
    for j in (0, 256): q[j:j + 22] *= .34; q[(j + 22):(j + 36)] = q[(j + 22):(j + 36)] * .62 + A3('#8f9886') * .38
    q[:, 0:4] *= .72; rgb(np.ascontiguousarray(q.swapaxes(0, 1)), 'dong-vom', 86)          # (on a turned body a picture's breadth runs up its side)
    g, h, f = noise(N, N, 160, 48, 4), noise(N, N, 30, 49, 4), soft(50, N, 5, 70); t = np.clip(.5 * g + .3 * h + .35 * f - .1, 0, 1); q = A3('#3f5a4c') + (A3('#8fb5a0') - A3('#3f5a4c')) * np.clip((t - .25) * 1.6, 0, 1)[..., None]; rgb(q, 'dong-xanh', 84)
def grass():
    """mown grass, 1.6 m a tile: short blades, straw between, a few bare specks; and the west lawn's new turf, in bands .56 m wide as the mower left them (2.24 m)"""
    for name, N, lo, hi, dry, n in (('co', 1024, '#3a531c', '#93a95a', .18, 15000), ('co-moi', 1024, '#40702a', '#9dcc62', .04, 15000)):
        im = np.zeros((N, N, 3), np.float32); im[:] = A3('#2a3713'); a, b = A3(lo), A3(hi); z, y_ = noise(N, N, 260, 61, 4), noise(N, N, 70, 62, 3)
        def put(x, y, i, r):
            t = r.random(); c = a + (b - a) * (t * .75 + .25 * z[int(y) % N, int(x) % N]); c = A3('#b3a56c') * (.7 + .35 * r.random()) if r.random() < dry * (.4 + 1.6 * y_[int(y) % N, int(x) % N]) else c; L = 13 + 16 * r.random(); th = r.normal(-1.45, .75); cv2.line(im, (int(x * 8), int(y * 8)), (int((x + L * math.cos(th)) * 8), int((y + L * math.sin(th)) * 8)), c.tolist(), 1 if r.random() < .5 else 2, cv2.LINE_AA, 3)
        scatter(N, n, 63, put)
        if name == 'co-moi': x = np.arange(N) / N * 4; w = np.tanh(np.sin(x * math.pi) * 6); im = im * (1 + .085 * w)[None, :, None] + np.array([3, 5, 1]) * np.clip(w, 0, 1)[None, :, None]
        im *= (.86 + .28 * z)[..., None]; rgb(im, name, 80)
def paving():
    """cement paving, grey with a warm cast, in slabs 3.05 m each way (a tile of two by two): joints, stains, hair cracks, a mark or two of gum; asphalt (2 m)"""
    N = 1536; g, h, f = noise(N, N, 700, 71, 5), noise(N, N, 130, 72, 4), noise(N, N, 5, 73, 2); q = A3('#cfcac0') * (.90 + .10 * g + .12 * (h - .5) + .07 * (f - .5))[..., None]; r = np.random.default_rng(74); k = N // 2
    for i in range(2):
        for j in range(2): q[i * k:(i + 1) * k, j * k:(j + 1) * k] *= .955 + .09 * r.random()
    b = np.clip((noise(N, N, 420, 75, 4) - .56) * 5, 0, 1)[..., None]; q = q * (1 - .07 * b); q = np.ascontiguousarray(q.astype(np.float32))
    for i in range(5):
        x, y, a = r.random() * N, r.random() * N, r.random() * 6.28; P = [(x, y)]
        for _ in range(26): a += r.normal(0, .28); x += 16 * math.cos(a); y += 16 * math.sin(a); P.append((x, y))
        for dx in (-N, 0, N):
            for dy in (-N, 0, N): cv2.polylines(q, [np.array([(u + dx, v + dy) for u, v in P], np.int32)], False, A3('#a39d91').tolist(), 1, cv2.LINE_AA)
    for i in range(70): x, y, s = r.random() * N, r.random() * N, 1.5 + 3 * r.random(); cv2.ellipse(q, (int(x), int(y)), (int(s * 1.5), int(s)), r.random() * 180, 0, 360, (A3('#7b766d') * (.8 + .4 * r.random())).tolist(), -1, cv2.LINE_AA)
    for j in (0, k): q[(j - 2) % N:(j - 2) % N + 5 if j else None] *= 1; [q.__setitem__(((j + d) % N,), q[(j + d) % N] * s) for d, s in ((-2, .80), (-1, .55), (0, .48), (1, .60), (2, 1.06))]; [q.__setitem__((slice(None), (j + d) % N), q[:, (j + d) % N] * s) for d, s in ((-2, .80), (-1, .55), (0, .48), (1, .60), (2, 1.05))]
    rgb(q, 'lat', 80); N = 768; g, f = noise(N, N, 260, 76, 4), noise(N, N, 3, 77, 2); q = A3('#76767a') * (.80 + .26 * g + .36 * (f - .5))[..., None]; rgb(q, 'nhua', 78)
def oldfloor():
    """the terrace's cement, grown grey and spotted, two slabs by two (2.0 by 2.1 m each), its joints filled with a pale paste (1585)"""
    N = 1024; g, h, f = noise(N, N, 420, 171, 5), noise(N, N, 90, 172, 4), noise(N, N, 5, 173, 2); q = A3('#928f8a') * (.86 + .16 * g + .16 * (h - .5) + .10 * (f - .5))[..., None]; r = np.random.default_rng(174); k = N // 2
    for i in range(2):
        for j in range(2): y, x = np.mgrid[0:k, 0:k] / k - .5; w = np.clip((np.maximum(np.abs(x), np.abs(y)) - .30) / .2, 0, 1); q[i * k:(i + 1) * k, j * k:(j + 1) * k] *= ((.95 + .08 * r.random()) * (.93 + .13 * w))[..., None]          # (lighter towards its edges)
    b = np.clip((noise(N, N, 260, 175, 4) - .55) * 5, 0, 1)[..., None]; q = np.ascontiguousarray((q * (1 - .16 * b)).astype(np.float32))
    for i in range(46): x, y, s = r.random() * N, r.random() * N, 1.5 + 3.5 * r.random(); cv2.ellipse(q, (int(x), int(y)), (int(s * 1.6), int(s)), r.random() * 180, 0, 360, (A3('#4c4a47') * (.8 + .5 * r.random())).tolist(), -1, cv2.LINE_AA)
    for j in (0, k): [q.__setitem__(((j + d) % N,), q[(j + d) % N] * (1 - t) + A3('#c9c4b9') * t) for d, t in ((-1, .45), (0, .75), (1, .45))]; [q.__setitem__((slice(None), (j + d) % N), q[:, (j + d) % N] * (1 - t) + A3('#c9c4b9') * t) for d, t in ((-1, .45), (0, .75), (1, .45))]
    rgb(q, 'nen-cu', 80)
def cope():
    """the cement on the parapets' tops, grown beige: broad stains with a hard edge where water stood, a hair crack, grains (1616, 1617)"""
    N = 512; g, h, f = noise(N, N, 190, 181, 5), noise(N, N, 40, 182, 4), noise(N, N, 3, 183, 2); q = np.ones((N, N, 3), np.float32) * (.90 + .10 * g + .07 * (h - .5) + .07 * (f - .5))[..., None]; s = np.clip((noise(N, N, 150, 184, 5) + .10 * (h - .5) - .56) * 14, 0, 1); s = s * (.75 + .25 * noise(N, N, 60, 185, 3)); q *= 1 - s[..., None] * np.array([.04, .14, .27])
    r = np.random.default_rng(186)
    for i in range(70): x, y, w = r.random() * N, r.random() * N, .8 + 1.8 * r.random(); cv2.circle(q, (int(x), int(y)), int(w), [.62 + .2 * r.random()] * 3, -1, cv2.LINE_AA)
    p = np.array([[0, 300.]] + [[x, 300 + 26 * math.sin(x * .013) + r.normal(0, 5)] for x in range(24, N, 24)] + [[N, 300.]]); cv2.polylines(q, [(p * 16).astype(np.int32)], False, [.70] * 3, 1, cv2.LINE_AA, 4); rgb(q.clip(0, 1) * 255, 'mui-tuong', 82)
def mesh():
    """chain-link: diamonds of wire, .24 m a tile; and the walk's own railing, its black wire net (.20 m)"""
    N = 256; p = Pen(N, N, 4); c = hexc('#aab0b4'); k = N / 4
    for i in range(-5, 10): p.line([(i * k, -4), (i * k + N + 8, N + 4)], mixc(c, (0, 0, 0), .20), 5.4); p.line([(i * k, N + 4), (i * k + N + 8, -4)], c, 5.4)
    save(p.done(), 'luoi-b40', 84); p = Pen(N, N, 4); c = hexc('#2c2a28')
    for i in range(0, 6): p.line([(i * N / 5, 0), (i * N / 5, N)], c, 5); p.line([(0, i * N / 5), (N, i * N / 5)], c, 5)
    save(p.done(), 'luoi-den', 84)
def soil():
    """the slope's dry earth under the brush (3 m)"""
    N = 768; g, h, f = noise(N, N, 300, 81, 5), noise(N, N, 60, 82, 4), noise(N, N, 5, 83, 2); q = A3('#b59d79') * (.66 + .34 * g + .18 * h + .14 * f)[..., None]; q = np.ascontiguousarray(q.astype(np.float32))
    def put(x, y, i, r): c = [A3('#7d6a4c'), A3('#94805c'), A3('#5e5138'), A3('#cbb88f'), A3('#83835a')][int(r.integers(5))]; a = r.random() * 6.28; L = 5 + 13 * r.random(); cv2.line(q, (int(x), int(y)), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), c.tolist(), 1, cv2.LINE_AA)
    scatter(N, 2600, 84, put); rgb(q, 'dat-doi', 80)
def seed():
    """the paper lanterns of a flame tree in seed: two sprays (256 dots each), salmon, rose and rust"""
    r = np.random.default_rng(91); p = Pen(1024, 512, 2)
    for cx in (256, 768):
        for i in range(5): a = -math.pi / 2 + (i - 2) * .36; p.line([(cx, 500), (cx + 380 * math.cos(a), 500 + 380 * math.sin(a))], hexc('#8a5a3a'), 4)
        for i in range(120):
            a, q = r.random() * 6.283, r.random() ** .55; x, y = cx + 215 * q * math.cos(a), 235 + 205 * q * math.sin(a); c = mixc(hexc('#cb6a48') if r.random() < .5 else hexc('#d98478'), hexc('#f8d2b8'), r.random() ** 1.25); s = 17 + 11 * r.random(); t = r.random() * 6.283; p.poly([(x + s * w * math.cos(t + b), y + s * w * math.sin(t + b)) for b, w in ((0, 1.25), (1.2, .85), (2.4, .8), (3.6, .8), (4.9, .85))], c); p.line([(x - s * .5 * math.cos(t), y - s * .5 * math.sin(t)), (x + s * 1.1 * math.cos(t), y + s * 1.1 * math.sin(t))], mixc(c, (110, 40, 20), .45), 1.6)
        for i in range(16): a, q = r.random() * 6.283, r.random() ** .5 * 220; leaf(p, cx + q * math.cos(a), 250 + q * .9 * math.sin(a), 46, 17, r.random() * 6.283, mixc(hexc('#4f7030'), hexc('#8fae58'), r.random()), n=7)
    save(bleed(p.done().resize((512, 256), Image.LANCZOS)), 'hoa-lua')
def foliage():
    """the skin of a dense bush (a tile of a thousand small leaves, layer on layer over the dark within), and its relief"""
    N = 768; q = np.zeros((N, N, 3), np.float32); q[:] = A3('#1d2715'); H = np.zeros((N, N), np.float32); z = noise(N, N, 170, 181, 3)
    def leaf_(x, y, L, W, a): t = np.linspace(0, 1, 6); w = np.sin(np.pi * t ** .85) * W / 2; c, s = math.cos(a), math.sin(a); u = np.concatenate([t * L, t[::-1] * L]); v = np.concatenate([w, -w[::-1]]); return np.stack([x + c * u - s * v, y + s * u + c * v], 1)
    for k, (n, lo, hi, L) in enumerate(((1500, '#26341a', '#3f522a', 40), (1700, '#364a24', '#5d7440', 38), (1500, '#4c6232', '#7f9558', 35), (620, '#6a8046', '#a9ba7c', 31))):
        a, b = A3(lo), A3(hi)
        def put(x, y, i, r, a=a, b=b, L=L, k=k): p = (leaf_(x, y, L * (.7 + .6 * r.random()), L * .36, r.random() * 6.283) * 16).astype(np.int32); c = (a + (b - a) * r.random() ** 1.2) * (.80 + .42 * z[int(y) % N, int(x) % N]); cv2.fillPoly(q, [p], c.tolist(), cv2.LINE_AA, 4); cv2.fillPoly(H, [p], float(k + .7 * r.random()), cv2.LINE_AA, 4)
        scatter(N, n, 190 + k, put)
    rgb(q, 'tan-la', 82); nmap(cv2.GaussianBlur(H, (0, 0), 1.2), .6, 'tan-la-n', 80)
def borrowed(names=('box', 'shrubs')):
    """leaves the garden at Malibu is drawn with (places/getty-villa/data/tex.py): the same hand"""
    import importlib.util
    s = importlib.util.spec_from_file_location('gv_tex', os.path.join(HERE, '../../getty-villa/data/tex.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); [getattr(m, n)() for n in names]
def woods():
    """the trees and bushes of the hill, whole (wood.py), and the two cypresses"""
    import importlib.util, wood; s = importlib.util.spec_from_file_location('gv_trees', os.path.join(HERE, '../../getty-villa/data/trees.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); big, low, tall = wood.sheets(m); save(bleed(big), 'cay', 84); save(bleed(low), 'bui', 84); save(bleed(tall), 'bach', 86)
if __name__ == '__main__':
    to(sys.argv[1]); [f() for f in (walls, flutes, key, teeth, lattice, copper, grass, paving, oldfloor, cope, mesh, soil, seed, foliage, borrowed, woods)]
