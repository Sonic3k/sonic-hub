"""Pictures of the Phan Đình Phùng school's surfaces, drawn here (colours and patterns read off photographs of 2005-2008; no photograph goes in)."""
import sys; sys.path.insert(0, '/home/claude/sch/make')
from texbase import *
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = '/home/claude/sch/fonts/'
def font(f, s, w=None):
    q = ImageFont.truetype(f, s)
    if w is not None:
        try: q.set_variation_by_axes(w)
        except Exception: pass
    return q
rgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
def slabs(S=1024, n=4):
    """the yard: cement slabs of .9 m, joints dark with dirt, stains"""
    k, e, r, u, v = tiles(S, S, n, n, 5, 3); f = fbm(S, S, 5, 5, 5, 6, .6); g = noise(S, S, 330, 330, 9); st = np.clip((fbm(S, S, 3, 3, 12, 4) - .55) * 3.2, 0, 1); c = mix(hexc('#7d776c'), hexc('#aaa498'), np.clip(f * .95 + (r[..., 0] - .5) * .24 + (g - .5) * .22, 0, 1)); c = c * (1 - .22 * st[..., None]); ed = np.clip(e / 9, 0, 1); c = c * (.86 + .14 * ed[..., None]); j = np.clip(e / 1.8, 0, 1); c = mix(hexc('#4e4a41'), c, j); save('slabs', c, 86); save('slabs_n', normal(np.clip(e, 0, 5) * .8 + f * 5 + g * 1.2, .5), 84)
def whitefl(S=1024, n=5):
    k, e, r, u, v = tiles(S, S, n, n, 3, 8); f = fbm(S, S, 14, 14, 15, 4, .6); g = noise(S, S, 420, 420, 6); c = mix(hexc('#d9d4c6'), hexc('#ece8dc'), np.clip(f * .7 + (r[..., 0] - .5) * .3 + (g - .5) * .35 + .15, 0, 1)); c = mix(hexc('#8f897b'), c, np.clip(e / 1.4, 0, 1)); save('whitefl', c, 88)
def patfl(S=1024):
    """the arcade's floor: cement tiles of 20 cm, four to a flower, ochre on brown"""
    y, x = np.mgrid[0:S, 0:S].astype(np.float32); n = 4; t = S / n; u = (x % t) / t * 2 - 1; v = (y % t) / t * 2 - 1; q = fbm(S, S, 20, 20, 4, 5, .6); r = np.hypot(u, v); a = np.arctan2(v, u); d = np.abs(u) + np.abs(v); st = lambda e, w=.02: np.clip(.5 - e / w, 0, 1)
    base = hexc('#b98a48'); dark = hexc('#7a4526'); lite = hexc('#d9b06a'); c = np.zeros((S, S, 3), np.float32) + base
    ring = st(np.abs(r - .72) - .10); c = mix(c, dark, ring); pet = st(r - (.34 + .20 * np.abs(np.cos(2 * a)) ** 1.6)); c = mix(c, dark, pet); c = mix(c, lite, st(r - (.20 + .16 * np.abs(np.cos(2 * a)) ** 2.4))); c = mix(c, dark, st(r - .075)); cor = np.hypot(np.abs(u) - 1, np.abs(v) - 1); c = mix(c, dark, st(cor - .46)); c = mix(c, lite, st(cor - .30)); c = mix(c, dark, st(cor - .12)); c = c * (.80 + .36 * q[..., None]); k, e, r_, _, _ = tiles(S, S, n * 2, n * 2, 3, 4); c = c * (.95 + .1 * r_[..., :1]); c = mix(hexc('#4a3522'), c, np.clip(e / 1.3, 0, 1)); save('patfl', c, 88)
def plank(H=1024, W=2048, m=(4., 2.), b=.2):
    g = wood(H, W, '#4a3a33', '#352923', '#63514a', 21, m, 16, .35, 1., .5); rs = np.random.default_rng(6); n = int(round(m[1] / b)); sh = H // n; out = np.zeros((H, W, 3), np.float32); hm = np.zeros((H, W), np.float32)
    for j in range(n):
        o = int(rs.integers(W)); y0 = j * sh; out[y0:y0 + sh] = np.roll(g[(int(rs.integers(H)) + np.arange(sh)) % H], o, 1) * rs.normal(1, .10); xj = int(rs.integers(W)); out[y0:y0 + sh, xj:xj + 4] *= .45; out[y0:y0 + 3] *= .42; hm[y0:y0 + 3] = -3
    w = fbm(H, W, 6, 12, 5, 5, .6); out = mix(out, hexc('#8a7a6c'), np.clip((w - .52) * 1.9, 0, .55)); save('plank', out, 88); save('plank_n', normal(cv2.GaussianBlur(hm, (0, 0), .9) + w * 4, .5), 84)
def terrazzo(S=512):
    r = np.random.default_rng(3); im = np.full((S * 2, S * 2, 3), rgb('#6f3f33'), np.uint8)
    for i in range(5200):
        x, y = r.integers(0, 2 * S, 2); a = r.uniform(2, 7); p = [(x + a * np.cos(t) * r.uniform(.5, 1), y + a * np.sin(t) * r.uniform(.5, 1)) for t in np.linspace(0, 6.28, 6)[:-1]]; c = rgb(['#8f5a48', '#a77a63', '#5a2f27', '#c9a78f', '#7d4a3b', '#4a2a24'][r.integers(6)])
        for dx in (0, -2 * S, 2 * S):
            for dy in (0, -2 * S, 2 * S): cv2.fillPoly(im, [np.array(p, np.int32) + [dx, dy]], c, cv2.LINE_AA) if -9 < x + dx < 2 * S + 9 and -9 < y + dy < 2 * S + 9 else None
    save('terrazzo', cv2.resize(im, (S, S), interpolation=cv2.INTER_AREA), 88)
def alpha(name, im, a, q=86): save(name, np.dstack([im, a]), q)
def lattice(W=1024, H=400, n=4):
    """the pierced parapet of the arcade: cement panels, a disc held by four bars; n panels across (2.6 m by .5 m)"""
    s = 2; A = Image.new('L', (W * s, H * s), 255); d = ImageDraw.Draw(A); w, h = W * s / n, H * s; b = h * .115
    for i in range(n):
        x0, x1 = i * w + b * .75, (i + 1) * w - b * .75; y0, y1 = b, h - b; cx, cy = (x0 + x1) / 2, h / 2; t = b * .62
        d.polygon([(x0 + t * 1.6, y0), (x1 - t * 1.6, y0), (cx + t * .4, cy - t * .9), (cx - t * .4, cy - t * .9)], 0); d.polygon([(x0 + t * 1.6, y1), (x1 - t * 1.6, y1), (cx + t * .4, cy + t * .9), (cx - t * .4, cy + t * .9)], 0); d.polygon([(x0, y0 + t * 1.2), (x0, y1 - t * 1.2), (cx - t * 1.5, cy)], 0); d.polygon([(x1, y0 + t * 1.2), (x1, y1 - t * 1.2), (cx + t * 1.5, cy)], 0); R = b * 1.15; d.ellipse([cx - R, cy - R, cx + R, cy + R], 255)
    a = np.array(A.resize((W, H), Image.LANCZOS)); f = fbm(H, W, 4, 10, 2, 4); c = np.stack([228 + 26 * f] * 3, 2) * np.array([1, .985, .95]); alpha('lattice', c, a)
def xvent(S=160):
    s = 4; A = Image.new('L', (S * s, S * s), 255); d = ImageDraw.Draw(A); q = S * s; b = q * .15; c = q / 2; t = q * .055
    for p in ([(b + t, b), (q - b - t, b), (c, c - t)], [(b + t, q - b), (q - b - t, q - b), (c, c + t)], [(b, b + t), (b, q - b - t), (c - t, c)], [(q - b, b + t), (q - b, q - b - t), (c + t, c)]): d.polygon(p, 0)
    a = np.array(A.resize((S, S), Image.LANCZOS)); alpha('xvent', np.full((S, S, 3), 246, np.float32), a, 90)
def skirt(W=2048, H=256):
    """the foot of the corridor's walls: whitewash flaking off at a ragged line; cut out of its picture"""
    x = np.arange(W); e = .30 + .34 * noise(1, W, 1, 9, 3)[0] + .16 * noise(1, W, 1, 40, 5)[0] + .06 * noise(1, W, 1, 160, 8)[0]; y = 1 - (np.arange(H) + .5) / H; f = fbm(H, W, 5, 40, 11, 5, .6); a = (y[:, None] < e[None] + (f - .5) * .22); c = mix(hexc('#b9b2a4'), hexc('#dfdace'), np.clip(f * 1.1 + (.35 - y[:, None]) * -.4, 0, 1)); c = c * (.72 + .28 * np.clip(y[:, None] * 5, 0, 1))[..., None]; alpha('skirt', c, a * 255.)
def leafp(name, w, h, cols, rows, frac, glass, frame='#33211d', line='#cfc08c', seed=3, W=256):
    """a leaf of a door or a window: glazed above (cols × rows, thin cream bars), a panel lined in cream below (frac of the height)"""
    H = int(W * h / w); s = 3; im = Image.new('RGB', (W * s, H * s), rgb(frame)); d = ImageDraw.Draw(im); p = W * s / w; m = .085 * p; b = .016 * p; y1 = H * s * (1 - frac) - (m * .5 if frac else m); gx0, gx1, gy0 = m, W * s - m, m; d.rectangle([gx0, gy0, gx1, y1], rgb(line)); r = np.random.default_rng(seed)
    for i in range(cols):
        for j in range(rows):
            a = gx0 + b + i * (gx1 - gx0 - b) / cols; c = gx0 + (i + 1) * (gx1 - gx0 - b) / cols; e = gy0 + b + j * (y1 - gy0 - b) / rows; f = gy0 + (j + 1) * (y1 - gy0 - b) / rows; g = np.array(rgb(glass)) * r.uniform(.86, 1.08); d.rectangle([a, e, c, f], tuple(int(min(255, q)) for q in g))
    if frac: Y0 = y1 + m; Y1 = H * s - m * 1.3; d.rectangle([gx0, Y0, gx1, Y1], outline=rgb(line), width=int(b * 1.5)); d.rectangle([gx0 + b * 3.4, Y0 + b * 3.4, gx1 - b * 3.4, Y1 - b * 3.4], rgb('#3d2822'))
    a = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, W, 8, 4, 5, 4); save(name, a * (.86 + .28 * f[..., None]), 90); return H
def louvleaf(name='dlouv', w=.6, h=1.9, W=192, n=26, frame='#3b2523', slat='#54373a'):
    H = int(W * h / w); im = np.zeros((H, W, 3), np.float32) + hexc(frame); m = int(.075 / w * W); y = np.arange(H); t = ((y - m) / ((H - 2 * m) / n)) % 1; row = hexc(slat)[None] * (1.18 - .95 * t[:, None] ** 1.5); mid = H // 2; keep = (y >= m) & (y < H - m) & (np.abs(y - mid) > m * .5); im[keep, m:W - m] = row[keep][:, None]; f = fbm(H, W, 9, 3, 4, 4); save(name, im * (.82 + .36 * f[..., None]), 90)
def olddoor(name='olddoor', w=.55, h=2.4, W=192):
    H = int(W * h / w); s = 3; im = Image.new('RGB', (W * s, H * s), rgb('#2f2220')); d = ImageDraw.Draw(im); p = W * s / w; L = rgb('#c9b98a')
    for y0, y1 in ((.12, .62), (.74, 1.42), (1.54, 2.26)):
        for g in (0, .035): d.rectangle([(.09 + g) * p, (y0 + g) * p, (w - .09 - g) * p, (y1 - g) * p], outline=L, width=int(.009 * p))
    a = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, W, 8, 3, 9, 4); save(name, a * (.84 + .3 * f[..., None]), 90)
def text(d, xy, s, f, fill, anchor='mm', stroke=0, sf=None): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)
def board(W=1536, H=512):
    """the blackboard on the last day: the class's number, hearts"""
    f = fbm(H, W, 3, 9, 3, 5, .6); g = noise(H, W, 60, 8, 7); c = mix(hexc('#173f37'), hexc('#2a5a4e'), np.clip(f * .8 + g * .3, 0, 1)); im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)); L = Image.new('L', (W, H), 0); d = ImageDraw.Draw(L); F = lambda s: font(FD + 'PatrickHand-Regular.ttf', s)
    d.text((W * .52, H * .47), '12C2', font=F(330), fill=215, anchor='mm', stroke_width=3, stroke_fill=120)
    def heart(x, y, s, w): t = np.linspace(0, 2 * np.pi, 60); d.line([(x + s * 16 * np.sin(a) ** 3 / 16, y - s * (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) / 16) for a in t], fill=205, width=w, joint='curve')
    heart(W * .17, H * .36, 74, 7); heart(W * .78, H * .64, 46, 6); heart(W * .775, H * .22, 26, 5); heart(W * .235, H * .62, 24, 5)
    r = np.random.default_rng(3)                                          # (what else was scribbled there that morning: strokes and loops, no words taken over)
    for x, y, w, h, n in ((.085, .20, .10, .09, 5), (.10, .80, .13, .10, 7), (.30, .84, .12, .07, 6), (.70, .85, .16, .08, 8), (.93, .22, .08, .09, 4), (.90, .86, .10, .08, 5)):
        t = np.linspace(0, n * 2 * np.pi, n * 26); d.line([(W * (x + w * (q / t[-1] - .5)) + 13 * np.sin(q) + r.normal(0, 1.2), H * y + H * h * .42 * np.cos(q) * (.6 + .4 * np.sin(q * .37)) + r.normal(0, 1.2)) for q in t], fill=165, width=4, joint='curve')
    d.ellipse([W * .815, H * .26, W * .925, H * .46], outline=170, width=5); d.line([(W * .845, H * .455), (W * .83, H * .53), (W * .87, H * .458)], fill=170, width=5)
    a = np.array(L.filter(ImageFilter.GaussianBlur(.8))).astype(np.float32) / 255 * np.clip(.35 + 1.1 * noise(H, W, 150, 420, 5), 0, 1); save('board', mix(np.array(im).astype(np.float32), hexc('#e9e6da'), a), 90)
def crest(W=384, H=300):
    """the blue book over the entrance with the school's name on it"""
    s = 3; im = Image.new('RGBA', (W * s, H * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w, h = W * s, H * s; P = [(0, .10), (.14, .04), (.34, .05), (.5, .14), (.66, .05), (.86, .04), (1, .10), (.93, .84), (.74, .82), (.5, .95), (.26, .82), (.07, .84)]
    d.polygon([(.01 * w + x * w * .98, y * h) for x, y in P], rgb('#e9e4d2') + (255,)); d.polygon([(.5 * w + (x - .5) * w * .93, .49 * h + (y - .49) * h * .92) for x, y in P], rgb('#20317f') + (255,)); F = font(FD + 'BeVietnamPro-Bold.ttf', int(h * .098)); Y = rgb('#e3c34a') + (255,); d.ellipse([w * .20, h * .22, w * .40, h * .22 + w * .20], outline=(240, 240, 235, 255), width=int(w * .014)); text(d, (w * .68, h * .34), 'THPT', font(FD + 'BeVietnamPro-Bold.ttf', int(h * .16)), Y); text(d, (w * .5, h * .68), 'PHAN ĐÌNH PHÙNG', F, Y); a = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32); alpha('crest', a[..., :3], (a[..., 3] > 127) * 255., 90)
def posters():
    B = lambda s, k='Bold': font(FD + f'BeVietnamPro-{k}.ttf', s); W, H = 640, 600
    for n, bg, L in (('poster05a', '#2f5b45', [('HỌC GIỎI', 62, '#b0322c'), ('HỌC CHĂM', 62, '#b0322c'), ('PHONG CÁCH ĐẸP', 50, '#b0322c'), ('XỨNG ĐÁNG LÀ HỌC SINH', 30, '#2a3f8f'), ('PHAN ĐÌNH PHÙNG', 46, '#b0322c')]), ('poster05b', '#a8262c', [('Nhà trường văn hóa', 48, '#2f6b4a'), ('THẦY DẠY GIỎI', 62, '#b0322c'), ('HỌC SINH VĂN MINH', 42, '#2a3f8f'), ('THANH LỊCH HIỆN ĐẠI', 42, '#2a3f8f')])):
        im = Image.new('RGB', (W, H), rgb(bg)); d = ImageDraw.Draw(im); o = [(.07, .10), (.20, .05), (.38, .06), (.5, .14), (.62, .06), (.80, .05), (.93, .10), (.90, .88), (.70, .84), (.5, .93), (.30, .84), (.10, .88)]; d.polygon([(x * W + 7, y * H + 10) for x, y in o], rgb('#d8a93a')); d.polygon([(x * W, y * H) for x, y in o], rgb('#f0eee4')); y = .27
        for s, z, c in L: text(d, (W * .5, H * y), s, B(z), rgb(c)); y += .125 if len(L) == 5 else .15
        save(n, np.array(im).astype(np.float32) * (.93 + .12 * fbm(H, W, 3, 3, 4, 4)[..., None]), 90)
    def flower(d, x, y, r, rs):
        for k, (R, c) in enumerate(((1., '#e0a51e'), (.84, '#f2c832'))):
            for i in range(18): a = i / 18 * 6.283 + k * .17 + rs.uniform(-.05, .05); q = np.array([np.cos(a), np.sin(a)]); n = np.array([-q[1], q[0]]); d.polygon([tuple(np.array([x, y]) + v) for v in (q * r * .3 - n * r * .09, q * r * .66 * R - n * r * .15, q * r * R, q * r * .66 * R + n * r * .15, q * r * .3 + n * r * .09)], rgb(c))
        d.ellipse([x - r * .40, y - r * .40, x + r * .40, y + r * .40], rgb('#7a3f1c')); d.ellipse([x - r * .24, y - r * .24, x + r * .24, y + r * .24], rgb('#56602a'))
    for n, L in (('poster07a', [('Học giỏi – Học chăm', 54, '#2f7a4a', .13), ('PHONG CÁCH ĐẸP', 56, '#c0302c', .25), ('Xứng đáng là học sinh', 38, '#2f57a0', .37), ('PHAN ĐÌNH PHÙNG', 52, '#c0302c', .49)]), ('poster07b', [('Nhà trường văn hóa', 44, '#2a3f9a', .10), ('THẦY DẠY GIỎI', 66, '#c0302c', .24), ('Học sinh văn minh', 46, '#2f7a4a', .38), ('thanh lịch, hiện đại', 46, '#2f7a4a', .48)])):
        y = np.linspace(0, 1, H)[:, None, None]; sky = hexc('#5fb4df') * (1 - y) + hexc('#e6f2f2') * y; cl = np.clip((fbm(H, W, 3, 4, 8, 5) - .48) * 3, 0, 1)[..., None]; im = Image.fromarray(np.clip(sky * (1 - cl) + 248 * cl, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); rs = np.random.default_rng(len(n) + ord(n[-1])); d.rectangle([0, H * .965, W, H], rgb('#4f7a3a'))
        for x, yy, r in ((.10, .84, 62), (.30, .90, 52), (.47, .84, 58), (.63, .80, 66), (.80, .87, 72), (.95, .80, 50), (.20, .96, 40), (.55, .97, 40), (.72, .98, 36)): d.line([(x * W, yy * H), (x * W + 6, H)], fill=rgb('#4a7a34'), width=8); flower(d, x * W, yy * H, r, rs)
        for s, z, c, yy in L: text(d, (W * .5, H * yy), s, B(z, 'ExtraBold'), rgb(c), stroke=4, sf=(255, 255, 255))
        save(n, np.array(im).astype(np.float32), 90)
def signs():
    B = lambda s, k='Bold': font(FD + f'BeVietnamPro-{k}.ttf', s); S = lambda s: font('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', s)
    im = Image.new('RGB', (512, 144), rgb('#efeee8')); d = ImageDraw.Draw(im); d.rectangle([8, 8, 503, 135], outline=rgb('#2f6b5a'), width=4); d.ellipse([206, 20, 310, 124], rgb('#eab02a'), outline=rgb('#c8452c'), width=4); text(d, (258, 72), '14', B(64), rgb('#c8452c')); text(d, (108, 72), '12C2', S(56), rgb('#22336f')); text(d, (406, 72), '11D3', S(56), rgb('#b02a34')); save('sign14', np.array(im), 92)
    im = Image.new('RGB', (768, 208), rgb('#2c5ea8')); d = ImageDraw.Draw(im); text(d, (384, 66), 'VĂN PHÒNG PHẨM', B(74), (246, 246, 240)); text(d, (384, 150), 'PHOTOCOPY', B(70), rgb('#f2d23a')); save('signvpp', np.array(im), 90)
    im = Image.new('RGB', (320, 112), rgb('#e9e7de')); d = ImageDraw.Draw(im); text(d, (160, 54), 'THỂ CHẤT', B(52), rgb('#b0322c')); save('signtc', np.array(im), 90)
    im = Image.new('RGB', (1024, 256), rgb('#1f4f96')); d = ImageDraw.Draw(im); d.rectangle([8, 8, 1015, 247], outline=(240, 240, 235), width=4); text(d, (512, 46), 'SỞ GIÁO DỤC VÀ ĐÀO TẠO HÀ NỘI', B(36), (244, 244, 238)); text(d, (512, 104), 'TRƯỜNG TRUNG HỌC PHỔ THÔNG', B(48), (244, 244, 238)); text(d, (512, 186), 'PHAN ĐÌNH PHÙNG', B(92, 'ExtraBold'), rgb('#f4d64a')); save('signgate', np.array(im), 90)
    im = Image.new('RGB', (448, 640), rgb('#dfe3cf')); d = ImageDraw.Draw(im); d.rectangle([0, 0, 448, 96], rgb('#b4302c')); text(d, (224, 34), 'NỘI QUY', B(40), (250, 240, 220)); text(d, (224, 74), 'TRƯỜNG HỌC', B(28), (250, 240, 220)); r = np.random.default_rng(5)
    for i in range(19): y = 122 + i * 26; c = rgb('#b4302c') if i % 7 == 6 else rgb('#3f4a44'); d.rectangle([34, y, 34 + int(r.uniform(.55, .98) * 380), y + 9], c)
    d.rectangle([0, 606, 448, 640], rgb('#2f6fb0')); save('notice', np.array(im), 88)
def grates():
    """iron gates: the folding kind, and the stair's with its rings"""
    s = 3; W, H = 256, 512; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A)
    for i in range(9): x = (i + .5) * W * s / 9; d.line([(x, 0), (x, H * s)], fill=255, width=4 * s)
    for i in range(9):
        for j in range(5): x = (i + .5) * W * s / 9; w = W * s / 9; y0 = (j + .12) * H * s / 5; y1 = (j + .88) * H * s / 5; d.line([(x, y0), (x + w, y1)], fill=255, width=3 * s); d.line([(x + w, y0), (x, y1)], fill=255, width=3 * s); d.line([(x - W * s, y0), (x + w - W * s, y1)], fill=255, width=3 * s); d.line([(x + w - W * s, y0), (x - W * s, y1)], fill=255, width=3 * s)
    d.rectangle([0, 0, W * s, 9 * s], 255); d.rectangle([0, H * s - 9 * s, W * s, H * s], 255); alpha('foldgate', np.zeros((H, W, 3), np.float32) + 235, np.array(A.resize((W, H), Image.LANCZOS)))
    A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); r = W * s / 6
    for j in range(8):
        for i in range(4): cx = (i + (.5 if j % 2 else 0)) * r * 2; cy = (j + .5) * r * 1.62; d.regular_polygon((cx, cy, r * .82), 6, outline=255, width=4 * s) if hasattr(d, 'regular_polygon') else None; d.line([(cx + r * .82, cy), (cx + r * 1.18, cy)], fill=255, width=4 * s)
    d.rectangle([0, 0, W * s - 1, H * s - 1], outline=255, width=12 * s); d.line([(0, H * s * .52), (W * s, H * s * .52)], fill=255, width=9 * s); alpha('ringgate', np.zeros((H, W, 3), np.float32) + 235, np.array(A.resize((W, H), Image.LANCZOS)))
def rails(W=768, w=1.31, h=.72):
    """the windows' iron rails: plain bars; bars with curls under the pipe"""
    H = int(W * h / w); s = 3; p = W * s / w
    for name, curls in (('railc', 1), ('railp', 0)):
        A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); n = 9; y = lambda v: (h - v) * p; d.rectangle([0, y(.035), W * s, y(.008)], 255)
        for i in range(n): x = (i + .5) * w / n * p; d.line([(x, y(0)), (x, y(h))], fill=255, width=int(.013 * p))
        if curls:
            d.line([(0, y(h - .20)), (W * s, y(h - .20))], fill=255, width=int(.011 * p)); c = w / n
            for i in range(n):
                for sg in (-1, 1):
                    cx = (i + .5) * c + sg * c * .29; cy = h - .10; q = []
                    for t in np.linspace(-1.6, 3.6, 26): r = .046 * (1 - .13 * (t + 1.6)); q.append(((cx + sg * r * math.cos(t)) * p, y(cy + r * math.sin(t))))
                    d.line(q, fill=255, width=int(.009 * p), joint='curve')
        c = np.zeros((H, W, 3), np.float32) + hexc('#7d6e58'); alpha(name, c * (.8 + .4 * fbm(H, W, 6, 9, 4, 4))[..., None], np.array(A.resize((W, H), Image.LANCZOS)), 88)
def brickgrid(W=256, H=640):
    """a window filled with bricks set apart, light between them"""
    s = 2; A = Image.new('L', (W * s, H * s), 0); d = ImageDraw.Draw(A); n, m = 5, 17
    for j in range(m):
        for i in range(-1, n + 1): x = (i + (.5 if j % 2 else 0)) * W * s / n; y = j * H * s / m; d.rectangle([x + W * s / n * .16, y + 2, x + W * s / n * .84, y + H * s / m * .72], fill=255); d.rectangle([0, y + H * s / m * .72, W * s, y + H * s / m], fill=255)
    f = fbm(H, W, 12, 5, 4, 4); alpha('brickgrid', (np.zeros((H, W, 3), np.float32) + hexc('#7d4434')) * (.7 + .6 * f)[..., None], np.array(A.resize((W, H), Image.LANCZOS)))
def rooftile(name, cols, moss, seed, S=1024, nx=11, ny=8, wild=.5):
    """interlocking clay tiles (2.4 m square): each its own tone, a rib down its side, its lower edge in shadow, moss where water lies"""
    k, e, r, u, v = tiles(S, S, nx, ny, 0, seed); f = fbm(S, S, 5, 5, seed + 2, 5, .6); g = noise(S, S, 240, 240, seed + 4); a = r[..., 0]; C = np.array([hexc(q) for q in cols]); i = np.minimum((a * len(C)).astype(int), len(C) - 1); c = C[i] * (1 + (r[..., 1:2] - .5) * .30) * (.80 + .32 * f[..., None] + .14 * (g[..., None] - .5))
    rib = np.exp(-((u - .12) / .06) ** 2) + .7 * np.exp(-((u - .55) / .10) ** 2); hm = rib * 3.2 + (1 - v) * -3.0 + v * 3.0 + f * 2; c = c * (.84 + .22 * rib[..., None]); lo = np.clip((v - .90) / .10, 0, 1) ; hi = np.clip((.10 - v) / .10, 0, 1); c = c * (1 - .45 * hi[..., None]) * (1 + .08 * lo[..., None]); m = np.clip((fbm(S, S, 7, 7, seed + 9, 5, .6) - .52) * 4, 0, 1) * (.5 + .5 * v); c = mix(c, hexc('#5d6038'), m * moss); d = np.clip((fbm(S, S, 4, 4, seed + 12, 4) - .5) * 3, 0, 1); c = c * (1 - wild * .4 * d[..., None]); save(name, c, 84); save(name + '_n', normal(hm, .55), 82)
def hoopboard(W=512, H=320):
    im = Image.new('RGB', (W, H), rgb('#e4e4da')); d = ImageDraw.Draw(im); d.rectangle([5, 5, W - 6, H - 6], outline=rgb('#2c3440'), width=14); d.rectangle([W * .36, H * .46, W * .64, H * .88], outline=rgb('#2c3440'), width=12); a = np.array(im).astype(np.float32) * (.86 + .22 * fbm(H, W, 4, 6, 3, 4)[..., None]); save('hoop', a, 88); S = 128; A = Image.new('L', (S * 3, S * 3), 0); d = ImageDraw.Draw(A)
    for i in range(-6, 12): d.line([(i * S * .5, 0), (i * S * .5 + S * 3, S * 3)], fill=255, width=9); d.line([(i * S * .5, S * 3), (i * S * .5 + S * 3, 0)], fill=255, width=9)
    alpha('net', np.zeros((S, S, 3), np.float32) + 240, np.array(A.resize((S, S), Image.LANCZOS)) > 90 and None if False else np.array(A.resize((S, S), Image.LANCZOS)))
if __name__ == '__main__':
    slabs(); whitefl(); patfl(); plank(); terrazzo(); lattice(); xvent(); skirt(); print(leafp('doorleaf', .72, 3.0, 2, 5, .30, '#c6c08a'), leafp('casement', .62, 1.9, 2, 4, 0, '#bcbf9c', seed=5), leafp('casetop', .62, .62, 2, 2, 0, '#bcbf9c', seed=6), leafp('archdoor', .75, 2.9, 2, 5, .26, '#8f9478', frame='#231a18', seed=8), leafp('bwin', .80, 1.9, 2, 4, 0, '#39403e', frame='#241c1c', line='#171313', seed=9)); louvleaf(); olddoor(); board(); crest(); posters(); signs(); grates(); rails(); brickgrid(); rooftile('tileold', ['#8b7d6e', '#9a8b7a', '#7d6d60', '#a08e7e', '#8a6f5f', '#776c62'], .55, 31); rooftile('tilered', ['#a8604a', '#b56c52', '#9c5643', '#b97a60', '#a1604c'], .12, 41, wild=.4); hoopboard()
