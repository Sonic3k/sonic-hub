"""python3 moctex.py : the pictures only the landmarks wear → ../tex : the citadel's old brick, rubble and dressed stone, openwork of cement, the rose window, the tablet over the north gate"""
import numpy as np, cv2, math, os; from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.abspath(__file__)) + '/../tex/'; R = np.random.default_rng(7)
def save(n, a, q=88): Image.fromarray(a).save(T + n + '.webp', quality=q, method=6)
def cloud(n, s, seed):
    """soft noise that meets itself at the edges, about 0"""
    r = np.random.default_rng(seed); o = np.zeros((n, n), np.float32); w = 1.
    for k in range(4):
        m = s * 2 ** k; g = r.random((m, m)).astype(np.float32); g = np.tile(g, (3, 3)); o += w * cv2.resize(g, (3 * n, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, n:2 * n]; w *= .5
    o -= o.mean(); return o / o.std()
def bricks(n=1024, rows=18, per=6):
    a = np.zeros((n, n, 3), np.float32); a[:] = (112, 104, 92); h = n / rows; w = n / per
    for r in range(rows):
        x = (r % 2) * w * .5 + R.uniform(-6, 6); c = 0
        while c < per:
            L = w * (1 if R.random() < .75 else .5); b = np.array([[116, 80, 66], [104, 74, 62], [126, 94, 78], [88, 68, 60], [76, 66, 60], [128, 104, 88]][R.integers(6)], float) * R.uniform(.82, 1.12); y0, y1 = int(r * h + 3), int((r + 1) * h - 3)
            for q in (0, -n, n): x0, x1 = int(x + q + 3), int(x + q + L - 3); cv2.rectangle(a, (x0, y0), (x1, y1), b.tolist(), -1)
            x += L; c += L / w
    a = cv2.GaussianBlur(a, (0, 0), 1.6); g = cloud(n, 5, 1); f = cloud(n, 60, 2); a *= (1 + .07 * f)[..., None]; m = np.clip(g * .5 - .15, 0, .75)[..., None]; a = a * (1 - m) + np.array([74, 72, 62]) * m; l = np.clip(cloud(n, 9, 3) * .5 - .55, 0, .5)[..., None]; a = a * (1 - l) + np.array([150, 146, 132]) * l; save('oldbrick', a.clip(0, 255).astype(np.uint8))
def rubble(n=1024, k=95):
    p = R.random((k, 2)) * n; P = np.concatenate([p + [i * n, j * n] for i in (-1, 0, 1) for j in (-1, 0, 1)]); y, x = np.mgrid[0:n, 0:n]; d1 = np.full((n, n), 1e9, np.float32); d2 = d1.copy(); who = np.zeros((n, n), np.int32)
    wx = x + 9 * cloud(n, 16, 4); wy = y + 9 * cloud(n, 16, 5)
    for i, (px, py) in enumerate(P):
        if not (-200 < px < n + 200 and -200 < py < n + 200): continue
        d = np.hypot(wx - px, (wy - py) * 1.25); c = d < d1; d2 = np.where(c, d1, np.minimum(d2, d)); d1 = np.where(c, d, d1); who[c] = i % k
    col = np.array([[150, 132, 108], [134, 120, 102], [164, 148, 124], [122, 112, 98], [146, 126, 98], [160, 152, 138]], float)[R.integers(0, 6, k)] * R.uniform(.85, 1.12, k)[:, None]; a = col[who]; e = np.clip((d2 - d1) / 14, 0, 1)[..., None]; a = a * e + np.array([172, 166, 152]) * (1 - e); a *= (1 + .06 * cloud(n, 70, 6) + .05 * cloud(n, 6, 8))[..., None]; save('rubble', cv2.GaussianBlur(a, (0, 0), 1).clip(0, 255).astype(np.uint8))
def ashlar(n=1024):
    a = np.zeros((n, n, 3), np.float32); a[:] = (178, 174, 164); h = n // 4
    for r in range(4):
        for c in range(2):
            x = c * n // 2 + (r % 2) * n // 4; v = np.array([186, 182, 171]) * R.uniform(.92, 1.05)
            for q in (0, -n, n): cv2.rectangle(a, (x + q + 3, r * h + 3), (x + q + n // 2 - 3, (r + 1) * h - 3), v.tolist(), -1)
    a = np.where((a == (178, 174, 164)).all(-1, keepdims=True), np.array([128, 122, 110], np.float32), a).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 1.4); a *= (1 + .035 * cloud(n, 80, 9) + .05 * cloud(n, 5, 10))[..., None]; m = np.clip(cloud(n, 7, 11) * .4 - .45, 0, .45)[..., None]; a = a * (1 - m) + np.array([110, 106, 94]) * m; save('ashlar', a.clip(0, 255).astype(np.uint8))
def openwork(W=1024, H=512):
    """six-sided holes in a slab of cement, a frame round them"""
    a = np.zeros((H, W, 4), np.uint8); c = 178 + 9 * cloud(1024, 40, 12)[:H, :W] + 9 * cloud(1024, 6, 13)[:H, :W]; a[..., :3] = np.stack([c, c * .985, c * .94], -1).clip(0, 255); m = np.full((H, W), 255, np.uint8); s = 78; dx = s * 1.5 + 13; dy = s * math.sqrt(3) + 15
    for i in range(-1, 9):
        for j in range(-1, 5):
            x = 70 + i * dx; y = 60 + j * dy + (i % 2) * dy / 2; cv2.fillPoly(m, [np.array([[x + s * math.cos(t), y + s * math.sin(t)] for t in np.arange(6) * math.pi / 3], np.int32)], 0, cv2.LINE_AA)
    m[:26] = 255; m[-26:] = 255; m[:, :26] = 255; m[:, -26:] = 255; a[..., 3] = m; save('openwork', a, 90)
def rose(n=1024):
    """a round window of eight petals round eight, white stone, blue glass"""
    S = 2; N = n * S; a = np.zeros((N, N, 3), np.uint8); a[:] = (52, 82, 112); c = N / 2; r = R
    for _ in range(420): x, y = r.random(2) * N; s = r.uniform(18, 60) * S; cv2.fillConvexPoly(a, np.array([[x, y - s], [x + s * .8, y], [x, y + s], [x - s * .8, y]], np.int32), [int(v) for v in np.array([[44, 74, 108], [70, 104, 134], [96, 130, 150], [40, 60, 84], [120, 140, 140], [66, 92, 110]])[r.integers(6)]], cv2.LINE_AA)
    w = (236, 230, 208); L = int(15 * S)
    for i in range(8): t = i * math.pi / 4; cv2.circle(a, (int(c + .205 * N * math.cos(t)), int(c + .205 * N * math.sin(t))), int(.205 * N), w, L, cv2.LINE_AA)
    for i in range(8): t = (i + .5) * math.pi / 4; cv2.circle(a, (int(c + .345 * N * math.cos(t)), int(c + .345 * N * math.sin(t))), int(.095 * N), w, int(L * .8), cv2.LINE_AA)
    cv2.circle(a, (int(c), int(c)), int(.47 * N), w, int(L * 2.2), cv2.LINE_AA); cv2.circle(a, (int(c), int(c)), int(.045 * N), w, -1, cv2.LINE_AA); y, x = np.mgrid[0:N, 0:N]; a[np.hypot(x - c, y - c) > .49 * N] = w; save('rose', cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA), 90)
def tablet(W=768, H=320):
    """the three characters cut over the arch in 1805, 'Chính Bắc Môn', to be read from the right"""
    c = 196 + 8 * cloud(1024, 30, 14)[:H, :W] + 9 * cloud(1024, 5, 15)[:H, :W]; a = Image.fromarray(np.stack([c, c * .98, c * .93], -1).clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(a); f = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', 188, index=3)
    for i, ch in enumerate('門北正'): d.text((130 + i * 254, H / 2 - 12), ch, font=f, fill=(122, 114, 100), anchor='mm'); 
    d.rectangle((10, 10, W - 11, H - 11), outline=(140, 132, 118), width=6); save('tablet', np.asarray(a.convert('RGB')))
def soot(n=1024):
    """a century of soot, rain and lime on plaster (Nhà thờ Lớn's front): dark, run down in streaks, pale where it has flaked. 'soot': its upper storeys, 'wash': its foot and the body behind, which are paler"""
    fine, mid, low = cloud(n, 90, 31), cloud(n, 22, 32), cloud(n, 4, 33); r = np.random.default_rng(34)
    def runs(w, h, seed): q = np.random.default_rng(seed).random((h, w)).astype(np.float32); q = np.tile(q, (3, 3)); q = cv2.resize(q, (3 * n, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, n:2 * n]; q -= q.mean(); return q / q.std()
    a, b, c = runs(150, 4, 35), runs(60, 3, 36), runs(24, 2, 39); st = .5 * a + .6 * b + .6 * c; k = lambda x, e0, e1: np.clip((x - e0) / (e1 - e0), 0, 1)[..., None]; speck = cloud(n, 70, 37) + .5 * cloud(n, 150, 40); where = cloud(n, 5, 41)
    base = np.array([124, 117, 105.])[None, None] * (1 + .05 * fine + .09 * mid + .09 * st + .07 * low)[..., None]; base = base * (1 - .55 * k(st + .7 * low, .2, 2.5)); flake = k(speck + .9 * where + .3 * mid, 1.5, 2.8); base = base * (1 - .3 * flake) + np.array([170, 163, 149.]) * .3 * flake; save('soot', base.clip(0, 255).astype(np.uint8))
    base = np.array([192, 186, 173.])[None, None] * (1 + .03 * fine + .04 * mid + .05 * low + .035 * st)[..., None]; dark = k(st + .8 * low + .3 * mid, .2, 3.2); base = base * (1 - .6 * dark); warm = k(cloud(n, 7, 38), .7, 2.4); base = base * (1 - .3 * warm) + np.array([196, 172, 134.]) * .3 * warm; save('wash', base.clip(0, 255).astype(np.uint8))
def bush(n=512, k=5200):
    """clipped leaves, a metre of them ('bush'), and the same with small heads of flowers in between ('blooms')"""
    r = np.random.default_rng(51)
    for name in ('bush', 'blooms'):
        a = np.zeros((n, n, 3), np.uint8); a[:] = (34, 48, 20)
        for i in range(k):
            x, y = r.integers(0, n, 2); f = i / k; c = np.array([58, 84, 32.]) * (.45 + .75 * f) * r.uniform(.8, 1.25) + np.array([30, 26, 6]) * (f > .8) * r.random(); e = (int(r.integers(4, 8)), int(r.integers(2, 4))); t = float(r.uniform(0, 180))
            for dx in (-n, 0, n):
                for dy in (-n, 0, n):
                    if -9 < x + dx < n + 9 and -9 < y + dy < n + 9: cv2.ellipse(a, (int(x + dx), int(y + dy)), e, t, 0, 360, c.clip(0, 255).tolist(), -1, cv2.LINE_AA)
        if name == 'blooms':
            for i in range(420):
                x, y = r.integers(8, n - 8, 2); c = np.array([(178, 50, 44), (214, 172, 58), (146, 74, 138), (226, 214, 200), (190, 62, 70)][r.integers(5)], float)
                for q in range(6): t = q * math.pi / 3; cv2.circle(a, (int(x + 4.5 * math.cos(t)), int(y + 4.5 * math.sin(t))), 4, (c * r.uniform(.8, 1.1)).clip(0, 255).tolist(), -1, cv2.LINE_AA)
                cv2.circle(a, (int(x), int(y)), 2, (206, 168, 70), -1, cv2.LINE_AA)
        save(name, a, 86)
bricks(); rubble(); ashlar(); openwork(); rose(); tablet(); soot(); bush()
