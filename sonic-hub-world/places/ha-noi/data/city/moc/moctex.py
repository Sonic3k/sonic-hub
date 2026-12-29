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
# ── the English school at the corner of Kim Mã and Vạn Bảo ──
G_ = '/usr/share/fonts/truetype/google-fonts/ofl/'
def face(n, s, w=None):
    f = ImageFont.truetype(G_ + dict(r='roboto/Roboto[wdth,wght].ttf', m='montserrat/Montserrat[wght].ttf', o='opensans/OpenSans[wdth,wght].ttf')[n], s)
    if w: f.set_variation_by_axes([100, w] if n != 'm' and len(f.get_variation_axes()) > 1 and f.get_variation_axes()[0]['name'] in (b'Width', 'Width') else [w, 100] if len(f.get_variation_axes()) > 1 else [w])
    return f
def says(d, box, t, n='r', w=700, ink='#ffffff', left=False):
    """words as large as the box takes them"""
    x0, y0, x1, y1 = box; s = 220
    while s > 6 and ((b := d.textbbox((0, 0), t, font=face(n, s, w)))[2] - b[0] > x1 - x0 or b[3] - b[1] > y1 - y0): s -= 2
    b = d.textbbox((0, 0), t, font=face(n, s, w)); d.text((x0 - b[0] if left else (x0 + x1 - b[0] - b[2]) / 2, (y0 + y1 - b[1] - b[3]) / 2), t, font=face(n, s, w), fill=ink)
KM = dict(bang=(0, 0, 1034, 126), do=(0, 130, 506, 110), cam=(510, 130, 446, 110), m1=(0, 244, 473, 148), m2=(477, 244, 473, 165), m3=(0, 414, 473, 165), cong=(477, 414, 396, 264), bA=(1280, 0, 256, 880), bB=(960, 130, 301, 553))      # where each of its boards lies on the sheet, in points (moc.py: km_pic)
def km_boards(W=1536, H=896):
    """what hung on the fence and on the houses, with what it was for and nobody's name: the white board of years, the red cloth of 12/2010, the boards and the two long cloths of 2012 and after"""
    S = 2; im = Image.new('RGB', (W * S, H * S), '#8a8a86'); d = ImageDraw.Draw(im); B = lambda n: tuple(S * v for v in KM[n])
    x, y, w, h = B('bang'); d.rectangle([x, y, x + w, y + h], fill='#efeeea'); m = x + w // 2; d.rectangle([x, y + h * .74, m - 4, y + h], fill='#23386e'); d.rectangle([m + 4, y + h * .42, x + w, y + h * .56], fill='#23386e'); says(d, (x + 60, y + h * .77, m - 60, y + h * .97), 'TRUNG TÂM ANH NGỮ'); c = x + 150
    d.polygon([(c - 62, y + 40), (c, y + 62), (c + 62, y + 40), (c + 62, y + 128), (c, y + 150), (c - 62, y + 128)], fill='#1d1d22'); d.line([(c, y + 62), (c, y + 150)], fill='#efeeea', width=7); says(d, (c + 110, y + 40, m - 60, y + 100), 'English', 'm', 700, '#1d1d22', True); says(d, (c + 110, y + 112, m - 90, y + 146), 'Language Centre', 'm', 500, '#1d1d22', True)
    says(d, (m + 60, y + 24, x + w - 60, y + h * .34), 'LUYỆN THI TIẾNG ANH', 'r', 700, '#23386e'); says(d, (m + 60, y + h * .64, x + w - 60, y + h * .92), 'DU HỌC  ·  HỌC BỔNG', 'r', 800, '#2a4d9c')
    x, y, w, h = B('do'); d.rectangle([x, y, x + w, y + h], fill='#c4241f'); d.rectangle([x, y, x + w, y + h * .2], fill='#e8e2da'); says(d, (x + 60, y + h * .28, x + w - 60, y + h * .60), 'TUYỂN SINH LIÊN TỤC', 'r', 800); says(d, (x + 160, y + h * .67, x + w - 160, y + h * .90), 'CÓ CÁC LỚP BUỔI TỐI', 'r', 600, '#ffd84a')
    x, y, w, h = B('cam'); d.rectangle([x, y, x + w, y + h], fill='#e0852c'); d.polygon([(x + w * .62, y), (x + w, y), (x + w, y + h), (x + w * .52, y + h)], fill='#f0ede4'); says(d, (x + 40, y + h * .16, x + w * .52, y + h * .46), 'TIẾNG ANH', 'r', 800); says(d, (x + 40, y + h * .56, x + w * .50, y + h * .84), 'TRẺ EM', 'r', 800, '#fff2b0'); [d.ellipse([x + w * a - 26, y + h * b - 26, x + w * a + 26, y + h * b + 26], fill=c_) for a, b, c_ in ((.70, .3, '#3f8fc4'), (.80, .62, '#d8453a'), (.90, .3, '#4f9c44'))]
    x, y, w, h = B('m1'); d.rectangle([x, y, x + w * .38, y + h], fill='#f0efea'); d.rectangle([x + w * .38, y, x + w, y + h], fill='#1f3a78'); says(d, (x + 30, y + h * .34, x + w * .35, y + h * .62), 'ANH NGỮ', 'm', 700, '#1d1d22'); says(d, (x + w * .41, y + h * .12, x + w * .97, y + h * .32), 'THÔNG TIN DU HỌC & HỌC BỔNG', 'r', 700); says(d, (x + w * .44, y + h * .44, x + w * .94, y + h * .60), 'MỸ · ANH · CANADA · ÚC · SINGAPORE', 'r', 700); says(d, (x + w * .52, y + h * .72, x + w * .86, y + h * .87), 'MIỄN PHÍ TƯ VẤN', 'r', 600)
    x, y, w, h = B('m2'); d.rectangle([x, y, x + w, y + h], fill='#eef0ea'); d.polygon([(x, y + h * .86), (x + w, y + h * .74), (x + w, y + h), (x, y + h)], fill='#2f8fd0'); says(d, (x + 24, y + h * .12, x + w * .50, y + h * .28), 'KHÓA HỌC MỚI', 'r', 800, '#d8872c'); [d.rounded_rectangle([x + 24 + i * w * .16, y + h * .40, x + 10 + (i + 1) * w * .16, y + h * .60], 8, fill=c_) for i, c_ in enumerate(('#d8453a', '#4f9c44', '#3f8fc4'))]; [says(d, (x + w * a, y + h * b, x + w * (a + .12), y + h * (b + .42)), s_, 'm', 800, c_) for a, b, s_, c_ in ((.58, .24, 'A', '#d8453a'), (.71, .16, 'B', '#d8b02a'), (.84, .26, 'C', '#4f9c44'))]; says(d, (x + 20, y + h * .89, x + w * .8, y + h * .98), 'TRUNG TÂM ANH NGỮ', 'r', 700)
    x, y, w, h = B('m3'); d.rectangle([x, y, x + w, y + h], fill='#eceae2'); d.rectangle([x + 16, y + h * .30, x + w * .58, y + h * .84], fill='#d8712c'); d.rectangle([x + 16, y + h * .60, x + w * .58, y + h * .84], fill='#4f9c44'); says(d, (x + 24, y + h * .10, x + w * .56, y + h * .26), 'LUYỆN THI CẤP TỐC', 'r', 700, '#7a4a30'); says(d, (x + 40, y + h * .36, x + w * .54, y + h * .54), 'TIẾNG ANH TRẺ EM'); says(d, (x + 40, y + h * .66, x + w * .54, y + h * .79), 'TIẾNG ANH NGƯỜI LỚN'); [d.rounded_rectangle([x + w * a, y + h * b, x + w * (a + .13), y + h * (b + .30)], 10, fill=c_) for a, b, c_ in ((.63, .16, '#3f8fc4'), (.80, .22, '#d8b83a'), (.67, .54, '#c8503c'), (.83, .58, '#4f9c44'))]; [says(d, (x + w * (a + .02), y + h * (b + .05), x + w * (a + .11), y + h * (b + .25)), s_, 'm', 700) for a, b, s_ in ((.63, .16, 'Hi'), (.80, .22, 'Yes'), (.67, .54, 'Go'), (.83, .58, 'OK'))]
    x, y, w, h = B('cong'); d.rectangle([x, y, x + w, y + h], fill='#c9c9c5'); d.rectangle([x + 10, y + 10, x + w - 10, y + h - 10], outline='#a9aaa6', width=6); says(d, (x + 70, y + h * .40, x + w - 70, y + h * .52), 'TRUNG TÂM ĐÀO TẠO', 'r', 600, '#d0603a'); says(d, (x + 150, y + h * .56, x + w - 150, y + h * .67), 'QUỐC TẾ', 'r', 600, '#d0603a'); d.ellipse([x + w / 2 - 34, y + h * .14, x + w / 2 + 34, y + h * .14 + 68], fill='#2b2b30'); d.pieslice([x + w / 2 - 34, y + h * .14, x + w / 2 + 34, y + h * .14 + 68], 100, 300, fill='#c9c9c5'); says(d, (x + 90, y + h * .74, x + w - 90, y + h * .79), 'Tiếng Anh  ·  Kinh doanh  ·  Du lịch  ·  Khách sạn', 'r', 400, '#4a4a4c')
    x, y, w, h = B('bA'); d.rectangle([x, y, x + w, y + h], fill='#efefeb'); u = h / 11.
    from PIL import ImageFilter
    def soft(x0, y0, x1, y1, r=34): q = [int(v) for v in (x0, y0, x1, y1)]; im.paste(im.crop(q).filter(ImageFilter.GaussianBlur(r)), q[:2])                  # (what were photographs of people on these cloths: left out of focus, nobody's face)
    def heads(x0, y0, x1, y1, seed):
        r = np.random.default_rng(seed); d.rectangle([x0, y0, x1, y1], fill='#b9bcbc')
        for i in range(2): cx = x0 + (x1 - x0) * (.32 + .38 * i); q = (x1 - x0) * .17; g = ('#5d6266', '#73787a')[i]; d.ellipse([cx - q, y0 + (y1 - y0) * .16, cx + q, y0 + (y1 - y0) * .16 + 2.4 * q], fill='#c9b3a2'); d.pieslice([cx - 1.1 * q, y0 + (y1 - y0) * .10, cx + 1.1 * q, y0 + (y1 - y0) * .10 + 2.2 * q], 180, 360, fill='#2e2c2c'); d.rounded_rectangle([cx - 1.9 * q, y0 + (y1 - y0) * .66, cx + 1.9 * q, y1 + 20], 30, fill=g)
        soft(x0, y0, x1, y1 + 22); d.rectangle([x0, y1, x1, y1 + 22], fill='#efefeb')
    says(d, (x + 90, y + u * .35, x + w - 40, y + u * .70), 'TRUNG TÂM ĐÀO TẠO', 'r', 700, '#4a4a4c'); says(d, (x + 90, y + u * .85, x + w - 160, y + u * 1.15), 'QUỐC TẾ', 'r', 700, '#4a4a4c'); d.ellipse([x + 26, y + u * .4, x + 78, y + u * .4 + 52], fill='#2b2b30'); d.rectangle([x, y + u * 1.6, x + w, y + u * 2.35], fill='#26282c'); says(d, (x + 50, y + u * 1.75, x + w - 50, y + u * 2.2), 'KHOA ANH NGỮ', 'r', 800)
    for i, (t1, t2) in enumerate((('CHUYÊN', 'NGÀNH'), ('GIAO TIẾP', ''), ('TRẺ EM', ''))):
        y0 = y + u * (2.35 + 2.35 * i); y1 = y0 + u * 2.35; m = x + w * (.54 if i % 2 == 0 else .46); L, Q = ((x, m), (m, x + w)) if i % 2 == 0 else ((m, x + w), (x, m)); heads(L[0], y0, L[1], y1 - 22, 60 + i); d.rectangle([Q[0], y0, Q[1], y1], fill='#b3272c'); says(d, (Q[0] + 22, y0 + u * .55, Q[1] - 22, y0 + u * .95), 'TIẾNG ANH', 'r', 800); says(d, (Q[0] + 22, y0 + u * 1.1, Q[1] - 22, y0 + u * 1.5), t1, 'r', 800); t2 and says(d, (Q[0] + 40, y0 + u * 1.62, Q[1] - 40, y0 + u * 2.0), t2, 'r', 800)
    d.rectangle([x, y + u * 9.4, x + w, y + h], fill='#26282c'); says(d, (x + 60, y + u * 9.8, x + w - 60, y + u * 10.3), 'TUYỂN SINH', 'r', 800)
    x, y, w, h = B('bB'); d.rectangle([x, y, x + w, y + h], fill='#f1f1ee'); u = h / 7.9; d.rectangle([x, y + u * 1.0, x + w, y + u * 4.35], fill='#d9e2e0'); d.ellipse([x + w * .10, y + u * 2.9, x + w * .95, y + u * 5.0], fill='#e9e7dc'); d.rectangle([x, y + u * 4.35, x + w, y + u * 5.0], fill='#f1f1ee'); cx, q = x + w * .60, w * .13; d.rounded_rectangle([cx - 2.0 * q, y + u * 3.35, cx + 2.0 * q, y + u * 4.5], 40, fill='#c9cfcc'); d.ellipse([cx - q, y + u * 2.3, cx + q, y + u * 3.5], fill='#c9a184'); d.rounded_rectangle([cx - 1.15 * q, y + u * 1.75, cx + 1.1 * q, y + u * 2.65], 16, fill='#2c2f33'); soft(x, y + u * 1.0, x + w, y + u * 4.4, 30); d.ellipse([x + 26, y + u * .3, x + 74, y + u * .3 + 48], fill='#2b2b30')
    says(d, (x + 100, y + u * .30, x + w * .72, y + u * .52), 'TRUNG TÂM ĐÀO TẠO', 'r', 600, '#4a4a4c', True); says(d, (x + 100, y + u * .60, x + w * .46, y + u * .80), 'QUỐC TẾ', 'r', 600, '#4a4a4c', True); d.rectangle([x, y + u * 4.40, x + w, y + u * 5.45], fill='#a8262a'); says(d, (x + 26, y + u * 4.52, x + w - 26, y + u * 4.84), 'KHOA KHÁCH SẠN, DU LỊCH', 'r', 800); says(d, (x + 26, y + u * 4.98, x + w - 26, y + u * 5.30), '& NGHỆ THUẬT ẨM THỰC', 'r', 800)
    for i, s_ in enumerate(('Chương trình chuẩn quốc tế', 'Cơ sở vật chất hiện đại', 'Thực tập tại khách sạn 5 sao')): says(d, (x + 50, y + u * (5.72 + .42 * i), x + w - 40, y + u * (5.94 + .42 * i)), '-  ' + s_, 'r', 500, '#4a4a4c', True)
    says(d, (x + 120, y + u * 7.15, x + w - 120, y + u * 7.55), 'TUYỂN SINH', 'r', 700, '#2b2b30')
    a = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32); g = np.tile(cloud(1024, 5, 71), (1, 2))[:H, :W]; a = a * (1 + .025 * g)[..., None]; a = a * .93 + 12; save('km_bang', a.clip(0, 255).astype(np.uint8), 90)
def km_panes(n=8, w=128, h=384):
    """a run of its windows, eight panes of 55 cm: dusk behind the glass, here and there a pale blind let down, and the sky on the upper part; km_kinh_e: which of them were lit of an evening, by tubes under the ceiling"""
    r = np.random.default_rng(81); W = n * w; y = np.linspace(0, 1, h)[:, None]; a = np.zeros((h, W, 3), np.float32); e = np.zeros((h, W, 3), np.float32); lit = [True, True, False, True, True, True, False, False]
    for i in range(n):
        x0 = i * w; g = np.array([54, 62, 68.]) * (1.25 - .55 * y[..., None]) + np.array([64, 76, 84.]) * np.clip(1 - y[..., None] * 1.7, 0, 1) * r.uniform(.5, 1.); g = np.broadcast_to(g, (h, w, 3)).copy()
        if i % 2: g[:, :8] *= .55                                                                    # (the leaf that slides behind)
        b = (0, .35, .62, 0, .22, .8, .15, .5)[i]; k = int(b * h)
        if k: g[:k] = g[:k] * .35 + np.array([176, 178, 172.]) * .62 * (1 + .05 * np.sin(np.arange(k) / 3.1))[:, None, None]
        a[:, x0:x0 + w] = g
        if lit[i]:
            q = np.array([226, 240, 236.]) * (.50 + .42 * np.clip(1 - np.abs(y[..., None] - .12) * 2.2, 0, 1)); q = np.broadcast_to(q, (h, w, 3)).copy(); q[int(h * .10):int(h * .10) + 7] = 255
            if k: q[:k] *= .62
            e[:, x0:x0 + w] = q * r.uniform(.72, 1.)
        a[:, x0:x0 + 3] *= .5; e[:, x0:x0 + 3] *= .3
    save('km_kinh', a.clip(0, 255).astype(np.uint8), 90); save('km_kinh_e', e.clip(0, 255).astype(np.uint8), 88)
def km_bricks(n=512, rows=8, per=4):
    """small bricks, or tiles laid like them, a metre by sixty-four centimetres of them, pale, to be tinted"""
    r = np.random.default_rng(95); a = np.full((n, n, 3), 150, np.float32); h, w = n / rows, n / per
    for i in range(rows):
        for j in range(per):
            v = 226 * r.uniform(.84, 1.08); x = (j + (i % 2) * .5) * w
            for q in (0, -n): cv2.rectangle(a, (int(x + q + 2), int(i * h + 2)), (int(x + q + w - 3), int((i + 1) * h - 3)), (v, v * r.uniform(.95, 1.02), v * r.uniform(.93, 1.02)), -1)
    a = cv2.GaussianBlur(a, (0, 0), .8) * (1 + .04 * cv2.resize(cloud(1024, 24, 96), (n, n)) + .05 * cv2.resize(cloud(1024, 4, 97), (n, n)))[..., None]; save('km_gach', a.clip(0, 255).astype(np.uint8), 88)
def km_screen(n=512):
    """the pierced blocks that closed the stair before it was glazed: white, a cross in each of thirty centimetres, an upright bar between"""
    m = np.zeros((n, n), np.uint8); c = n // 4
    for i in range(5):
        for j in range(5):
            x, y = i * c, j * c; cv2.line(m, (x, y), (x + c, y + c), 255, 21, cv2.LINE_AA); cv2.line(m, (x + c, y), (x, y + c), 255, 21, cv2.LINE_AA); cv2.rectangle(m, (x - 9, 0), (x + 9, n), 255, -1); cv2.rectangle(m, (0, y - 7), (n, y + 7), 255, -1)
    a = np.zeros((n, n, 4), np.uint8); q = 224 + 7 * cv2.resize(cloud(1024, 30, 91), (n, n)); a[..., :3] = np.stack([q, q, q * .985], -1).clip(0, 255); a[..., 3] = m; save('km_hoa', a, 88)
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1: [globals()[f]() for f in sys.argv[1:]]; sys.exit()                              # (python3 moctex.py km_boards km_panes km_bricks km_screen: those alone)
    bricks(); rubble(); ashlar(); openwork(); rose(); tablet(); soot(); bush(); km_boards(); km_panes(); km_bricks(); km_screen()
