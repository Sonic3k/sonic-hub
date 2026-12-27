"""python3 tntex.py : the pictures only this school wears → ../tex (tn_*.webp): its two washes, moss, the yard's slabs, the stage's tiles, letters, boards, plates, shutters, the curtains of three closing days"""
import numpy as np, cv2, math, os; from PIL import Image, ImageDraw, ImageFont
T = '/home/claude/tn/tex/'; F = '/usr/share/fonts/truetype/google-fonts/ofl/'; ANT = F + 'anton/Anton-Regular.ttf'; HEL = '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreheroscn-bold.otf'; ARI = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; SLAB = F + 'bitter/Bitter[wght].ttf'; HAND = '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrechorus-mediumitalic.otf'
def save(n, a, q=88): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(T + n + '.webp', quality=q, method=6)
def cloud(n, s, seed, m=None, w=.5, oct=4):
    """soft noise that meets itself at the edges, mean 0, spread 1 (n high, m wide)"""
    m = m or n; r = np.random.default_rng(seed); o = np.zeros((n, m), np.float32); k = 1.
    for i in range(oct):
        a, b = max(1, round(s * 2 ** i)), max(1, round(s * 2 ** i * m / n)); g = np.tile(r.random((a, b)).astype(np.float32), (3, 3)); o += k * cv2.resize(g, (3 * m, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, m:2 * m]; k *= w
    return (o - o.mean()) / o.std()
def runs(n, seed, m=None, sx=60, sy=3):
    """noise drawn out downward: what rain leaves on a wall"""
    m = m or n; r = np.random.default_rng(seed); g = np.tile(r.random((sy, sx)).astype(np.float32), (3, 3)); o = cv2.resize(g, (3 * m, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, m:2 * m]; return (o - o.mean()) / o.std()
S = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
def mix(a, c, k): return a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]
def wash(n, col, under, grey, seed, peel=1.25, old=1.):
    """limewash of many years: brushed, paler where a coat came off, the coat before it showing at the rims, grey plaster in a few places, rain in dark runs"""
    a = np.zeros((n, n, 3), np.float32) + np.array(col, np.float32); a *= (1 + .035 * cloud(n, 4, seed) + .018 * cloud(n, 60, seed + 1) + .02 * runs(n, seed + 2, sx=90, sy=5))[..., None]; c = cloud(n, 7, seed + 3, oct=6, w=.62); e = cloud(n, 3, seed + 4); d = c * .8 + e * .55
    a = mix(a, under, .55 * S(d, peel - .35, peel) * (1 - S(d, peel, peel + .10))); a = mix(a, np.array(col) * 1.07 + 6, .85 * S(d, peel, peel + .05)); a = mix(a, grey, .8 * S(d, peel + .75, peel + .85)); m = S(runs(n, seed + 5, sx=46, sy=3) * .7 + cloud(n, 5, seed + 6) * .6, .7, 2.2); a = mix(a, (118, 112, 84), .42 * old * m); a *= (1 - .05 * old * S(cloud(n, 26, seed + 7), .9, 2.4))[..., None]; return a
def moss(h, w, seed, foot=True):
    """moss and soot over a wall, clear at its rims: from the ground up (foot), or down a corner where the water runs"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); y /= h; x /= w; c = cloud(max(h, w), 9, seed, oct=5)[:h, :w]; r = runs(max(h, w), seed + 1, sx=70, sy=3)[:h, :w]; q = S(y + .16 * c + .10 * r, .42, .98) if foot else S(1 - np.abs(x * 2 - 1) * 1.25 + .24 * c + .20 * r, .10, .75) * S(y, 0, .06) * S(1 - y, 0, .05); t = cloud(max(h, w), 30, seed + 2)[:h, :w]; a = np.zeros((h, w, 4), np.float32)
    a[..., :3] = mix(np.zeros((h, w, 3), np.float32) + np.array((46, 45, 30), np.float32), (84, 88, 44), S(t * .6 + c * .5, .2, 1.5)); a[..., 3] = 255 * np.clip(q * (.80 + .16 * t), 0, .96); return a
def slabs(n=1536, k=12, seed=11):
    """square slabs of rough cement, a third of a metre, laid in rows that never quite meet, joints full of earth, some gone and mended"""
    r = np.random.default_rng(seed); a = np.zeros((n, n, 3), np.float32) + np.array((112, 104, 88), np.float32); h = n / k
    for j in range(k):
        x = r.uniform(0, h) if j % 2 else r.uniform(0, h * .4); u = x
        while u < x + n - 4:
            w = h * r.choice([1, 1, 1, .92, 1.08, .62]); w = min(w, x + n - u); c = np.array([[176, 168, 150], [166, 158, 142], [184, 175, 154], [158, 152, 138], [170, 160, 138]][r.integers(5)], float) * r.uniform(.94, 1.05); q = r.uniform(-2.5, 2.5, 8)
            for s in (0, -n): cv2.fillPoly(a, [np.array([[u + s + 4 + q[0], j * h + 4 + q[1]], [u + s + w - 4 + q[2], j * h + 4 + q[3]], [u + s + w - 4 + q[4], (j + 1) * h - 4 + q[5]], [u + s + 4 + q[6], (j + 1) * h - 4 + q[7]]], np.int32)], c.tolist(), cv2.LINE_AA)
            u += w
    b = cv2.GaussianBlur(a, (0, 0), 1.7); b = a * .35 + b * .65; b *= (1 + .055 * cloud(n, 90, seed + 1) + .045 * cloud(n, 6, seed + 2) + .03 * cloud(n, 24, seed + 3))[..., None]; b = mix(b, (134, 126, 108), .5 * S(cloud(n, 4, seed + 4), .5, 2.)); b = mix(b, (92, 92, 66), .38 * S(cloud(n, 7, seed + 5), 1.1, 2.4)); return b
def cement(n=1024, seed=31):
    a = np.zeros((n, n, 3), np.float32) + np.array((186, 176, 156), np.float32); a *= (1 + .030 * cloud(n, 80, seed) + .035 * cloud(n, 3, seed + 1))[..., None]; a = mix(a, (160, 150, 130), .35 * S(cloud(n, 9, seed + 2), .8, 2.2)); r = np.random.default_rng(seed)
    for _ in range(7):                                      # hair cracks
        p = r.random(2) * n; t = r.uniform(0, 6.3); P = [p]
        for _ in range(26): t += r.normal(0, .35); p = p + 14 * np.array([math.cos(t), math.sin(t)]); P.append(p)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n): cv2.polylines(a, [np.array([q + [ox, oy] for q in P], np.int32)], False, (138, 128, 110), 1, cv2.LINE_AA)
    return a
def flowertile(n=512):
    """the stage's cement tiles, 20 cm: pale, a red-brown ring of corners meeting, worn"""
    k = 4; s = n // k; q = np.zeros((s, s, 3), np.float32) + np.array((206, 186, 150), np.float32); im = Image.fromarray(q.astype(np.uint8)); d = ImageDraw.Draw(im); m = s / 2
    for cx, cy in ((0, 0), (s, 0), (0, s), (s, s)): d.ellipse([cx - s * .34, cy - s * .34, cx + s * .34, cy + s * .34], outline=(150, 82, 52), width=5); d.ellipse([cx - s * .17, cy - s * .17, cx + s * .17, cy + s * .17], fill=(168, 104, 66))
    d.polygon([(m, m - s * .22), (m + s * .22, m), (m, m + s * .22), (m - s * .22, m)], outline=(150, 82, 52)); d.ellipse([m - 7, m - 7, m + 7, m + 7], fill=(158, 92, 58)); d.rectangle([0, 0, s - 1, s - 1], outline=(150, 134, 108), width=2); a = np.tile(np.array(im, np.float32), (k, k, 1)); a = cv2.GaussianBlur(a, (0, 0), .9); a = mix(a, (196, 178, 146), .55 * S(cloud(n, 5, 41), -.4, 1.3)); return a * (1 + .05 * cloud(n, 40, 42))[..., None]
def earth(n=1024, seed=61):
    """trodden earth under old trees, four metres: grey-brown, pale where they run, damp in places, thin grass, grit, the small dry leaves of khayas"""
    a = np.zeros((n, n, 3), np.float32) + np.array((132, 116, 92), np.float32); a *= (1 + .055 * cloud(n, 5, seed) + .05 * cloud(n, 34, seed + 1) + .06 * cloud(n, 130, seed + 2))[..., None]; a = mix(a, (160, 144, 118), .55 * S(cloud(n, 4, seed + 3), .2, 1.7)); a = mix(a, (92, 80, 62), .55 * S(cloud(n, 7, seed + 4), .6, 2.)); a = mix(a, (96, 106, 62), .62 * S(cloud(n, 5, seed + 5) * .75 + cloud(n, 80, seed + 6) * .55, .75, 1.7)); r = np.random.default_rng(seed)
    def dab(c, R, w, col):
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                if -30 < c[0] + ox < n + 30 and -30 < c[1] + oy < n + 30: cv2.ellipse(a, (int((c[0] + ox) * 8), int((c[1] + oy) * 8)), (int(R[0] * 8), int(R[1] * 8)), w, 0, 360, col, -1, cv2.LINE_AA, 3)
    for _ in range(700): g = r.uniform(.6, 1.9); v = r.uniform(.8, 1.25); dab(r.random(2) * n, (g, g * r.uniform(.6, 1)), r.uniform(0, 180), [q * v for q in (150, 138, 118)])
    for _ in range(620):
        L = r.uniform(5, 9.5); w = r.uniform(0, 180); c = r.random(2) * n; col = np.array([(150, 108, 58), (118, 82, 46), (172, 140, 82), (104, 92, 50), (92, 64, 40)][r.integers(5)], float) * r.uniform(.8, 1.12); dab(c + [1.2, 1.4], (L, L * .36), w, (74, 64, 50)); dab(c, (L, L * .33), w, col.tolist())
    return cv2.GaussianBlur(a, (0, 0), .7)
def text(im, s, font, size, xy, fill, w=None, wght=None, anchor='mm', spread=0):
    """a line of letters, drawn out to be w wide"""
    f = ImageFont.truetype(font, size); 
    if wght: f.set_variation_by_axes([wght])
    b = f.getbbox(s, anchor='ls'); L = Image.new('L', (b[2] - b[0] + 8, b[3] - b[1] + 8), 0); ImageDraw.Draw(L).text((4 - b[0], 4 - b[1]), s, font=f, fill=255, anchor='ls')
    if w: L = L.resize((int(w), L.size[1]), Image.LANCZOS)
    x = xy[0] - (L.size[0] // 2 if anchor[0] == 'm' else 0); y = xy[1] - L.size[1] // 2; im.paste(Image.new(im.mode, L.size, fill), (int(x), int(y)), L); return L.size
def letters():
    """TIÊN HỌC LỄ HẬU HỌC VĂN: a brush's red on yellow, thin where the wash came through"""
    W, H = 2048, 256; im = Image.new('RGBA', (W, H), (150, 44, 34, 0)); L = Image.new('L', (W, H), 0); w = ('TIÊN', 'HỌC', 'LỄ', 'HẬU', 'HỌC', 'VĂN'); f = ImageFont.truetype(HEL, 176); x = 14; wd = [f.getlength(q) for q in w]; g = (W - 28 - sum(wd)) / (len(w) - 1); d = ImageDraw.Draw(L)
    for q, l in zip(w, wd): d.text((x, 196), q, font=f, fill=255, anchor='ls'); x += l + g
    a = np.zeros((H, W, 4), np.float32); c = cloud(W, 40, 51)[:H]; e = cloud(W, 130, 52)[:H]; a[..., :3] = np.array((152, 50, 38), np.float32) * (1 + .10 * c + .05 * e)[..., None]; k = np.array(L, np.float32) / 255; a[..., 3] = 255 * k * (1 - .85 * S(c * .6 + e * .6, 1.15, 1.55)); return a
def follow():
    """the green boards that count the classes' points"""
    W, H = 1024, 820; im = Image.new('RGB', (W, H), (26, 66, 50)); d = ImageDraw.Draw(im); d.rectangle([6, 6, W - 7, H - 7], outline=(70, 104, 84), width=7); text(im, 'BẢNG THEO DÕI', ARI, 66, (W / 2, 62), (222, 228, 214)); d.line([(30, 112), (W - 30, 112)], fill=(196, 208, 192), width=3); r = np.random.default_rng(5); C = ['LỚP', '6A', '6B', '6C', '6D', '6E', '7A', '7B', '7C', '7D', '7E', '7G']; X = np.linspace(40, W - 34, 9)
    for i, q in enumerate(C):
        y = 142 + i * 55; text(im, q, ARI, 34, (X[0] + 48, y), (216, 224, 210)); d.line([(30, y + 27), (W - 30, y + 27)], fill=(92, 126, 106), width=2)
        for j in range(1, 8):
            if i == 0: text(im, ('NỀ NẾP', 'HỌC TẬP', 'VỆ SINH', 'XẾP HÀNG', 'THỂ DỤC', 'TỔNG', 'XẾP LOẠI')[j - 1], ARI, 20, ((X[j] + X[j + 1]) / 2, y), (206, 216, 200))
            else: text(im, str(r.integers(7, 11)) if j < 6 else str(r.integers(41, 50)) if j == 6 else ('A', 'B')[int(r.random() < .3)], HAND, 40, ((X[j] + X[j + 1]) / 2 + r.normal(0, 4), y + r.normal(0, 3)), tuple(int(v * r.uniform(.8, 1)) for v in (236, 238, 226)))
    for x in X[1:]: d.line([(x, 118), (x, H - 26)], fill=(92, 126, 106), width=2)
    a = np.array(im, np.float32); return a * (1 + .05 * cloud(W, 9, 61)[:H] + .03 * cloud(W, 70, 62)[:H])[..., None]
def plates():
    """black plates over the doors, a room's number and the two classes that share it (morning, afternoon); two are read off his pictures: P.16 8B, 7A and 7B side by side"""
    W, H = 1024, 256; im = Image.new('RGB', (W, H), (22, 24, 24)); d = ImageDraw.Draw(im)
    for i, (a, b) in enumerate((('P.16', '8B'), ('P.15', '7A'), ('P.14', '7B'), ('P.13', '9G'), ('P.12', '6A'), ('P.11', '8G'), ('P.10', '9A'), ('P.9', '7G'))):
        x, y = (i % 4) * 256, (i // 4) * 128; d.rectangle([x + 3, y + 3, x + 252, y + 124], outline=(64, 66, 64), width=3); text(im, a, ARI, 34, (x + 128, y + 32), (208, 210, 200)); text(im, b, ARI, 62, (x + 128, y + 84), (226, 228, 218))
    return np.array(im, np.float32) * (1 + .05 * cloud(W, 60, 66)[:H])[..., None]
def gatesign():
    W, H = 1536, 400; im = Image.new('RGB', (W, H), (36, 78, 132)); d = ImageDraw.Draw(im); d.rectangle([10, 10, W - 11, H - 11], outline=(226, 226, 214), width=6); text(im, 'PHÒNG GIÁO DỤC QUẬN BA ĐÌNH', ARI, 62, (W / 2, 82), (232, 230, 216)); text(im, 'TRƯỜNG THCS THỐNG NHẤT', HEL, 172, (W / 2, 236), (236, 214, 92), w=1400); d.line([(W / 2 - 210, 342), (W / 2 + 210, 342)], fill=(232, 230, 216), width=4); a = np.array(im, np.float32); a = mix(a, (120, 92, 60), .5 * S(runs(W, 71, sx=80, sy=2)[:H] + cloud(W, 14, 72)[:H] * .5, 1.5, 2.6)); return a * (1 + .05 * cloud(W, 8, 73)[:H])[..., None]
def lane():
    """the lane's plate: white on blue"""
    W, H = 384, 256; im = Image.new('RGB', (W, H), (28, 74, 150)); d = ImageDraw.Draw(im); d.rectangle([8, 8, W - 9, H - 9], outline=(236, 238, 238), width=5); text(im, 'NGÕ 210', HEL, 88, (W / 2, 92), (242, 244, 244)); text(im, 'PHỐ ĐỘI CẤN', HEL, 50, (W / 2, 182), (242, 244, 244)); a = np.array(im, np.float32); return a * (1 + .05 * cloud(W, 9, 74)[:H])[..., None]
def shutter(w=256, h=720, col=(150, 158, 146), seed=81):
    """a leaf of planks in a frame, three panels, grey-green paint of many years, chalky, bare at the edges"""
    a = np.zeros((h, w, 3), np.float32) + np.array(col, np.float32); m = 26; hs = (h - m) / 3
    for j in range(3):
        y0, y1 = int(m + j * hs), int((j + 1) * hs); cv2.rectangle(a, (m, y0), (w - m, y1), (np.array(col) * .90).tolist(), -1); cv2.line(a, (m, y0), (w - m, y0), (np.array(col) * .52).tolist(), 5); cv2.line(a, (m, y0), (m, y1), (np.array(col) * .62).tolist(), 5); cv2.line(a, (m, y1), (w - m, y1), (np.array(col) * 1.14).tolist(), 4); cv2.line(a, (w - m, y0), (w - m, y1), (np.array(col) * 1.08).tolist(), 4)
        for x in np.linspace(m, w - m, 4)[1:-1]: cv2.line(a, (int(x), y0 + 4), (int(x), y1 - 4), (np.array(col) * .74).tolist(), 2)
    a = cv2.GaussianBlur(a, (0, 0), .9); n = 720; r = runs(n, seed, sx=80, sy=4)[:h, :w]; c = cloud(n, 12, seed + 1)[:h, :w]; a *= (1 + .05 * r + .05 * c)[..., None]; a = mix(a, (108, 92, 70), .6 * S(c * .7 + cloud(n, 60, seed + 2)[:h, :w] * .5, 1.25, 1.7)); a = mix(a, (84, 80, 66), .5 * S(np.mgrid[0:h, 0:w][0] / h + .05 * c, .86, 1.02)); return a
def curtain(lines, W=1408, H=960):
    """blue velvet, a red strip with the star of brass paper, white letters on black laths: as it hung for three closing days (his pictures; the words are the ones on them)"""
    x = np.arange(W, dtype=np.float32) / W; f = np.sin(x * 88 + 1.6 * np.sin(x * 17)) * .5 + np.sin(x * 211 + 2) * .25; a = np.zeros((H, W, 3), np.float32) + np.array((26, 44, 118), np.float32); a *= (1 + .16 * f)[None, :, None]; q = (x > .155) & (x < .335); a[:, q] = np.array((186, 24, 28), np.float32) * (1 + .10 * f[q])[None, :, None]; a *= (1 + .03 * cloud(W, 60, 91)[:H])[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); cx, cy, R = W * .245, H * .17, H * .092
    P = [(cx + (R if i % 2 == 0 else R * .40) * math.sin(i * math.pi / 5), cy - (R if i % 2 == 0 else R * .40) * math.cos(i * math.pi / 5)) for i in range(10)]
    for i in range(10): d.polygon([(cx, cy), P[i], P[(i + 1) % 10]], fill=(236, 190, 74) if i % 2 else (172, 122, 34))
    X0, X1 = W * .365, W * .985
    for i, (t, font, size, fill, w) in enumerate(lines):
        y = H * (.135 + .140 * i); g = H * .058
        for s in (-1, 1): d.line([(X0, y + s * g), (X1, y + s * g)], fill=(14, 18, 26), width=9)
        for q_ in (X0, X1): d.line([(q_, y - g), (q_, y + g)], fill=(14, 18, 26), width=9)
        if t: text(im, t, font, size, ((X0 + X1) / 2, y), fill, w=w and w * (X1 - X0), wght=800 if font == SLAB else None)
    return np.array(im, np.float32)
def chalk():
    """the lesson on the board, in a teacher's hand: no day on it, for it hangs there all the years"""
    W, H = 1280, 480; im = Image.new('RGB', (W, H), (34, 62, 50)); wh = (222, 226, 214); text(im, 'Ôn tập cuối năm', HAND, 70, (W / 2, 48), (236, 220, 150)); ImageDraw.Draw(im).line([(W / 2 - 180, 88), (W / 2 + 180, 88)], fill=wh, width=3); text(im, 'Sĩ số: 42', HAND, 36, (24, 36), wh, anchor='lm'); text(im, 'Vắng: 0', HAND, 36, (24, 78), wh, anchor='lm')
    for i, q in enumerate(('Bài 1. Giải phương trình:  x\u00b2 \u2013 5x + 6 = 0', 'Bài 2. Cho tam giác ABC vuông tại A,', '          đường cao AH. Chứng minh:', '          AH\u00b2 = BH . CH')): text(im, q, HAND, 44, (96, 152 + 62 * i), wh, anchor='lm')
    d = ImageDraw.Draw(im); A, B, C = (980, 200), (880, 380), (1204, 380)       # (the figure: a right angle at A)
    A = (880 + (1204 - 880) * .309, 380 - (1204 - 880) * .462); d.line([B, C, A, B], fill=wh, width=3); d.line([A, (A[0], 380)], fill=(236, 220, 150), width=3)
    for q, (x, y) in (('A', (A[0], A[1] - 26)), ('B', (B[0] - 26, 384)), ('C', (C[0] + 26, 384)), ('H', (A[0], 410))): text(im, q, HAND, 40, (x, y), wh)
    a = np.array(im, np.float32); c = cloud(W, 6, 95)[:H]; e = runs(W, 96, sx=20, sy=30)[:H]; a = a * (1 + .05 * c)[..., None] + 9 * S(c + e * .4, .2, 2.)[..., None]; return a
def banner():
    W, H = 1536, 192; im = Image.new('RGB', (W, H), (184, 26, 28)); text(im, 'THI ĐUA DẠY TỐT – HỌC TỐT', HEL, 128, (W / 2, H / 2 + 4), (244, 214, 70), w=1240); return np.array(im, np.float32) * (1 + .04 * cloud(W, 40, 97)[:H])[..., None]
if __name__ == '__main__':
    save('tn_vang', wash(1024, (228, 203, 142), (206, 158, 78), (176, 166, 140), 101)); save('tn_cam', wash(1024, (208, 152, 74), (190, 122, 52), (170, 156, 128), 121, peel=1.75, old=.6)); save('tn_trang', wash(1024, (222, 217, 200), (212, 190, 140), (170, 164, 148), 141, peel=1.6, old=.9)); save('tn_reu', moss(384, 1024, 151), 86); save('tn_reud', moss(1024, 256, 161, False), 86)
    save('tn_san', slabs(), 86); save('tn_xm', cement(), 86); save('tn_dat', earth(), 84); save('tn_hoa', flowertile()); save('tn_chu', letters(), 90); save('tn_bang', follow(), 90); save('tn_so', plates(), 90); save('tn_cong', gatesign(), 90); save('tn_ngo', lane(), 90); save('tn_canh', shutter()); save('tn_canhn', shutter(col=(96, 74, 58), seed=85)); save('tn_den', chalk(), 90); save('tn_bangron', banner(), 90)
    w = (232, 234, 238); K = lambda t: (t, ANT, 92, w, None); head = ('LỄ TỔNG KẾT', SLAB, 112, w, .80)
    save('tn_le02', curtain([head, ('NĂM HỌC 2001.2002 VÀ BÀN GIAO HÈ', ANT, 86, w, .90), ('TRƯỜNG THCS THỐNG NHẤT', ANT, 86, w, .76), ('', None, 0, w, None)]), 90)
    save('tn_le03', curtain([head, ('NĂM HỌC 2002.2003 VÀ BÀN GIAO HÈ', ANT, 86, w, .90), ('TRƯỜNG THCS THỐNG NHẤT', ANT, 86, w, .76), ('', None, 0, w, None)]), 90)
    save('tn_le05', curtain([head, ('VÀ BÀN GIAO HÈ', ANT, 86, w, .42), ('TRƯỜNG T.H.C.S THỐNG NHẤT', ANT, 86, w, .78), ('NĂM HỌC 2004 . 2005', ANT, 64, w, .60)]), 90)
    print('done')
