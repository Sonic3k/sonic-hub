"""python3 skins.py [folder] : the pictures the city's fronts wear besides those of the estate (vb/make/tex), all drawn by rule: nothing in them is a photograph.
rain   a storey of plastered wall as thirty rainy seasons leave it (4.2 m wide, goes on without an edge sideways; its height is one storey, top to foot): takes the house's paint
marks  what runs down under a sill, moss at a wall's foot, the stencils of those who drill concrete: laid over a wall in its own paint
goods  eight shops' worth of shelves: packets · bottles · shirts · bolts of silk · shoes and bags · lanterns and toys · drawers of herbs, jars of sweets · pots and pans
signs  small boards that stand out from a front, with plain words of a trade
ngoi   the old small tiles, black with moss
hedge  small leaves close together"""
import sys, os, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/'; LIB = '/usr/share/fonts/truetype/liberation/'
def noise(h, w, seed, f=2., k=1., ay=1.):
    """grain that goes on over the edges: k how fast it falls with the frequency, ay how much longer than wide its spots are"""
    r = np.random.default_rng(seed); n = np.fft.rfft2(r.normal(size=(h, w))); y, x = np.meshgrid(np.fft.fftfreq(h) * h, np.fft.rfftfreq(w) * w, indexing='ij'); q = np.hypot(x, y * ay); a = np.fft.irfft2(n * (q >= f) / np.maximum(q, 1) ** k, (h, w)); return (a - a.mean()) / a.std()
def save(d, n, a, q=92):
    """2048 square: glowpack.py keeps 1024 of a picture that size and only 256 of a smaller one"""
    a = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); Image.fromarray(cv2.resize(a, (2048, 2048), interpolation=cv2.INTER_CUBIC)).save(f'{d}/{n}.webp', quality=q, method=4)
def runs(S, r, n, x0, x1, y0, long_, wide, dark):
    """streaks of rain: how much each spot is darkened (0 … 1); they start at y0 (a row) and thin out downward"""
    a = np.zeros((S, S), np.float32); X = np.arange(S)[None, :].astype(np.float32); Y = np.arange(S)[:, None].astype(np.float32)
    for _ in range(n):
        x = r.uniform(x0, x1); L = min(S, long_ * r.lognormal(0, .75)); w = wide * r.lognormal(0, .55); t = np.clip((Y - y0) / max(L, 1), 0, 1); c = x + w * .5 * np.sin(Y / S * r.uniform(5, 14) + r.uniform(0, 6)); d = np.abs((X - c + S / 2) % S - S / 2); p = np.exp(-(d / (w * (1 - .55 * t))) ** 2) * (1 - t) ** r.uniform(.6, 1.6) * (Y >= y0); a = 1 - (1 - a) * (1 - np.clip(p * dark * r.uniform(.35, 1.), 0, 1))
    return a
def rain(S=1024):
    r = np.random.default_rng(11); base = .90 + .022 * noise(S, S, 1, 2, 1.2) + .010 * noise(S, S, 2, 30, .6); warm = noise(S, S, 3, 1, 1.6); c = np.stack([base + .012 * warm, base, base - .016 * warm], -1)
    # washed off in broad fields: the lime below shows lighter, its edge a little sharper on one side
    f = noise(S, S, 4, 2, 1.7, .55); m = np.clip((f - 1.05) * 6, 0, 1)[..., None]; c = c * (1 - m) + m * (c * .5 + .47)
    y = np.linspace(0, 1, S)[:, None]; g = noise(S, S, 5, 1, 1.4)
    top = np.clip(1 - y / (.055 + .05 * np.clip(g, -.8, 2.5)), 0, 1) ** .8; a = 1 - (1 - .72 * top) * (1 - runs(S, r, 150, 0, S, 0, 95, 5., .8)) * (1 - runs(S, r, 26, 0, S, 0, 420, 7., .62)); a *= np.clip(.82 + .22 * noise(S, S, 6, 6, 1.1), .3, 1.25)
    foot = np.clip((y - .90 + .035 * noise(S, S, 7, 2, 1.4)) / .10, 0, 1) ** 1.3 * .42; k = np.array([.17, .17, .145]); c = c * (1 - np.clip(a, 0, .93)[..., None]) + k * np.clip(a, 0, .93)[..., None]; c = c * (1 - foot[..., None]) + np.array([.42, .39, .33]) * foot[..., None]
    spots = np.clip(noise(S, S, 8, 40, .4) - 3.0, 0, 1)[..., None]; return c * (1 - .45 * spots)
def marks(S=1024):
    """cut to their own ragged outline, eight cells, four a row: under a wide sill, a narrow one, from an air conditioner's pipe, from a slab's corner / moss at the foot, and three stencils"""
    rgb = np.full((S, S, 3), .5, np.float32); al = np.zeros((S, S), np.float32); q = S // 4; H = S // 2; soft = lambda a, n: np.clip((a + .16 * n - .20) / .16, 0, 1)
    for i, (n, L, w, d) in enumerate(((90, 170, 2.6, .85), (64, 230, 2.4, .85), (9, 330, 4., .9), (60, 260, 3.6, .9))):
        r = np.random.default_rng(40 + i); a = np.zeros((H, q), np.float32); X = np.arange(q)[None, :]; Y = np.arange(H)[:, None]
        for _ in range(n):
            x = r.uniform(14, q - 14) if i < 2 else r.normal(q / 2, 5) if i == 2 else 12 + abs(r.normal(0, 46)); l = min(H - 26, L * r.lognormal(0, .5)); t = np.clip(Y / l, 0, 1); c = x + 2.5 * np.sin(Y / 40. + r.uniform(0, 6)); p = np.exp(-((X - c) / (w * r.lognormal(0, .4) * (1 - .5 * t))) ** 2) * (1 - t) ** r.uniform(.6, 1.5); a = 1 - (1 - a) * (1 - np.clip(p * d * r.uniform(.3, 1), 0, 1))
        a = a * np.clip(np.minimum(X, q - 1 - X) / 9., 0, 1) * np.clip((H - 1 - Y) / 20., 0, 1); al[:H, i * q:(i + 1) * q] = soft(a, noise(H, q, 60 + i, 24, .4)); rgb[:H, i * q:(i + 1) * q] = (.80 - .46 * a)[..., None] * np.array([1., .99, .92])
    # moss and mud at a foot: thickest at the bottom, ragged above
    # (it is laid a metre wide and a foot high, the cell is twice as high as wide: its spots are drawn five times as high as wide, to be round on the wall; it dies away toward both its ends, or it would stand on the wall like a strip pasted there)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, q)[None, :]; end = np.clip(np.minimum(x, 1 - x) / .34, 0, 1) ** .7; n = noise(H, q, 50, 1.5, 1.3, 1.6); m = noise(H, q, 52, 7, 1., 4.); a = np.clip((y - .50 - .62 * (1 - end) + .15 * n + .085 * m) / .45, 0, 1) ** 1.1 * .8 * np.clip(np.minimum(x, 1 - x) / .05, 0, 1); al[H:, :q] = soft(a, noise(H, q, 65, 22, .45, 4.)); rgb[H:, :q] = (.74 - .46 * a)[..., None] * np.array([.94, 1., .76])
    f = lambda s: ImageFont.truetype(LIB + 'LiberationSans-Bold.ttf', s); txt = Image.new('L', (S * 2, S * 2), 0); d = ImageDraw.Draw(txt); Q = S // 2
    for i, (l1, l2, s) in enumerate((('KHOAN CẮT', 'BÊ TÔNG', 74), ('KHOAN CẮT BÊ TÔNG', 'PHÁ DỠ NHÀ', 42), ('THÔNG TẮC', 'CỐNG', 72))):
        for j, t in enumerate((l1, l2)): b = d.textbbox((0, 0), t, font=f(s)); d.text(((i + 1) * Q + (Q - b[2]) / 2, 2 * H + 250 + j * s * 1.25), t, font=f(s), fill=255)
    a = np.asarray(txt.resize((S, S), Image.LANCZOS)).astype(np.float32) / 255; al[H:, q:] = np.clip(a * (.72 + .34 * noise(S, S, 51, 20, .5)), 0, 1)[H:, q:]; rgb[H:, q:] = (.13, .13, .14); rgb[H:, 3 * q:] = (.14, .18, .42); return np.dstack([np.clip(rgb, 0, 1), al])
hexc = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
def goods(S=2048):
    """drawn at 2048, eight cells of 512 x 1024: each a rack 1.2 m wide and 2.4 m high, dark between its boards"""
    r = np.random.default_rng(21); im = np.zeros((S, S, 3), np.float32); W, H = S // 4, S // 2; P = [hexc(c) for c in ('#c8463a', '#e9c23a', '#2f62a8', '#efece2', '#3f8a4a', '#e08a30', '#8a4a94', '#e6a9b8', '#4aa0b8', '#b98a5a', '#f3e3a0', '#7a1f1c')]
    def box(c, x0, y0, x1, y1, col, sh=.75):
        x0, y0, x1, y1 = (int(round(v)) for v in (x0, y0, x1, y1)); x0, y0 = max(x0, 0), max(y0, 0)
        if x1 <= x0 or y1 <= y0: return
        q = c[y0:y1, x0:x1]; t = np.linspace(1.08, sh, q.shape[1])[None, :, None]; q[:] = np.asarray(col) * t
    def shelves(c, n, wood, back): 
        c[:] = back; ys = np.linspace(0, H, n + 1)[1:]
        for y in ys: box(c, 0, y - 12, W, y, wood, 1.)
        return ys, H / n
    cell = lambda i: im[(i // 4) * H:(i // 4 + 1) * H, (i % 4) * W:(i % 4 + 1) * W]
    # packets: of every size and colour, a band and a spot on each
    c = cell(0); ys, d = shelves(c, 7, hexc('#a9835a'), hexc('#4a4038'))
    for y in ys:
        x = 4
        while x < W - 24:
            w = r.uniform(22, 62); h = r.uniform(.45, .86) * d; q = P[r.integers(len(P))] * r.uniform(.75, 1.05); box(c, x, y - 12 - h, min(W, x + w), y - 12, q); b = P[r.integers(len(P))]; box(c, x + 3, y - 12 - h * r.uniform(.55, .8), min(W, x + w - 3), y - 12 - h * r.uniform(.25, .45), b * .95); x += w + r.uniform(0, 5)
    # bottles and tins
    c = cell(1); ys, d = shelves(c, 6, hexc('#b9bcc0'), hexc('#564c42'))
    for k, y in enumerate(ys):
        x = 8; q0 = P[r.integers(len(P))]; g = hexc(('#3f5a30', '#5a3318', '#c9d6cf', '#7a1f1c', '#d9b44a', '#e6e2d6')[k % 6])
        while x < W - 26:
            w = r.uniform(22, 30); h = r.uniform(.62, .84) * d
            if k % 2: box(c, x, y - 12 - h * .62, x + w, y - 12, g, .5); box(c, x + w * .33, y - 12 - h, x + w * .67, y - 12 - h * .6, g * .9, .5); box(c, x, y - 12 - h * .45, x + w, y - 12 - h * .14, P[r.integers(4)] * .95, .7); box(c, x + w * .33, y - 12 - h - 5, x + w * .67, y - 12 - h, q0)
            else: box(c, x, y - 12 - h * .6, x + w, y - 12, q0 if r.random() < .6 else P[r.integers(len(P))], .55); box(c, x, y - 12 - h * .6 - 3, x + w, y - 12 - h * .6, (.8, .8, .8))
            x += w + 3
    # shirts and frocks on two rails, close together, seen from the front of the rail
    c = cell(2); c[:] = hexc('#cfc8ba') * .55
    for y0 in (24, H // 2 + 10):
        box(c, 0, y0 - 6, W, y0, (.75, .76, .78), 1.); x = 6
        while x < W - 30:
            w = r.uniform(26, 58); h = H * r.uniform(.30, .43); q = (P + [hexc('#1f2024'), hexc('#d9d4c8'), hexc('#6f7f98'), hexc('#c9b7a0')])[r.integers(16)] * r.uniform(.7, 1.0); xs = np.arange(int(x), min(W, int(x + w))); f = .82 + .2 * np.sin(np.linspace(0, r.uniform(6, 14), len(xs)) + r.uniform(0, 6)); top = y0 + 6 + (np.abs(np.linspace(-1, 1, len(xs))) * 20).astype(int)
            for j, xx in enumerate(xs): c[top[j]:int(y0 + h), xx] = q * f[j]
            if r.random() < .4: box(c, x + w * .2, y0 + h * .35, x + w * .8, y0 + h * .55, P[r.integers(len(P))])
            x += w * r.uniform(.72, 1.0)
    # bolts of silk lying in their shelves, ends to the street, scarves hanging before the lowest
    c = cell(3); ys, d = shelves(c, 6, hexc('#7a4a2a'), hexc('#3a2a20'))
    for k, y in enumerate(ys):
        x = 3
        while x < W - 20:
            w = r.uniform(34, 52); n = 4 if k < 4 else 3
            for j in range(n): q = (P + [hexc('#d4a24a'), hexc('#a3245a'), hexc('#1f5f6a')])[r.integers(15)] * r.uniform(.8, 1.05); h = (d - 16) / n; y1 = y - 12 - j * h; box(c, x, y1 - h + 2, x + w - 2, y1, q); box(c, x, y1 - h + 2, x + w - 2, y1 - h * .72, np.minimum(q * 1.35 + .05, 1)); box(c, x + 2, y1 - h * .4, x + w - 6, y1 - h * .32, q * .55)
            x += w
    # shoes in their pairs, bags above
    c = cell(4); ys, d = shelves(c, 8, hexc('#d9d6cc'), hexc('#8a8478') * .7)
    for k, y in enumerate(ys):
        x = 6
        while x < W - 44:
            q = (P + [hexc('#1a1a1c')] * 6 + [hexc('#5a3218')] * 4 + [hexc('#e9e6de')] * 2)[r.integers(24)] * .9
            if k < 2: w = r.uniform(58, 84); h = d * .7; box(c, x, y - 12 - h * .7, x + w, y - 12, q); cv2.ellipse(c, (int(x + w / 2), int(y - 12 - h * .7)), (int(w * .28), int(h * .3)), 0, 180, 360, (q * .8).tolist(), 5, cv2.LINE_AA); x += w + 8
            else:
                for j in (0, 1): cv2.ellipse(c, (int(x + 13 + j * 23), int(y - 14)), (11, int(d * .32)), 0, 180, 360, (q * (1 - .15 * j)).tolist(), -1, cv2.LINE_AA); cv2.ellipse(c, (int(x + 13 + j * 23), int(y - 14 - d * .14)), (5, int(d * .13)), 0, 0, 360, (q * .35).tolist(), -1, cv2.LINE_AA)
                x += 54
    # lanterns, masks, toys: red and gold, hung in strings
    c = cell(5); c[:] = hexc('#5a1a14') * .6; R_ = [hexc(v) for v in ('#d3202a', '#e8401c', '#f2b81c', '#c4161c', '#f27a1c', '#2f9a48', '#e84a8a', '#2f6ab8')]
    for x in np.arange(26, W, 50):
        y = r.uniform(0, 40)
        while y < H - 40:
            s = r.uniform(17, 33); q = R_[r.choice(8, p=[.26, .14, .18, .16, .10, .05, .06, .05])]
            if r.random() < .6: cv2.ellipse(c, (int(x), int(y + s)), (int(s * .82), int(s)), 0, 0, 360, (q * .72).tolist(), -1, cv2.LINE_AA); cv2.ellipse(c, (int(x - s * .2), int(y + s * .8)), (int(s * .4), int(s * .66)), 0, 0, 360, q.tolist(), -1, cv2.LINE_AA); box(c, x - s * .3, y - 2, x + s * .3, y + 5, (.95, .75, .2)); box(c, x - s * .3, y + 2 * s - 5, x + s * .3, y + 2 * s + 3, (.95, .75, .2)); box(c, x - 3, y + 2 * s + 3, x + 3, y + 2 * s + 20, (.9, .6, .15)); y += 2 * s + 22
            else: box(c, x - s * .8, y, x + s * .8, y + s * 1.7, q); box(c, x - s * .5, y + s * .4, x + s * .5, y + s * 1.2, R_[r.integers(8)]); y += s * 1.7 + 6
    # small drawers above, glass jars below: the herbalist's, and the sweet shop's
    c = cell(6); c[:] = hexc('#4a2c1a')
    for j in range(9):
        for i in range(7): x, y = 6 + i * 72, 8 + j * 60; q = hexc('#8a552f') * r.uniform(.85, 1.1); box(c, x, y, x + 67, y + 54, q, .85); box(c, x + 14, y + 12, x + 53, y + 26, hexc('#e8dcc0') * .9, 1.); cv2.circle(c, (x + 33, y + 39), 5, (.78, .62, .3), -1, cv2.LINE_AA)
    for k, y in enumerate((H * .66, H * .82, H * .985)):
        box(c, 0, y - 10, W, y, hexc('#a9835a'), 1.); x = 5
        while x < W - 40: q = [hexc(v) for v in ('#7a1c18', '#c9581c', '#d9a23a', '#8a5a2a', '#5f6a2a', '#a83a2a', '#e2c48a', '#3a2018')][r.integers(8)]; h = H * .125; box(c, x, y - 10 - h, x + 46, y - 10, q * 1.1, .6); box(c, x + 5, y - 10 - h * .95, x + 12, y - 14, np.minimum(q + .35, 1), 1.); box(c, x + 2, y - 10 - h - 9, x + 44, y - 10 - h, (.80, .16, .14) if r.random() < .5 else (.85, .84, .8)); x += 50
    # pots, pans, kettles: tin and enamel, hung and stacked
    c = cell(7); c[:] = hexc('#6a665e') * .55
    for j in range(5):
        x = 4
        while x < W - 40:
            s = r.uniform(24, 42); y = 20 + j * 98 + r.uniform(-8, 8); g_ = r.uniform(.55, .9); cv2.circle(c, (int(x + s), int(y + s)), int(s), (g_ * .62, g_ * .63, g_ * .65), -1, cv2.LINE_AA); cv2.circle(c, (int(x + s), int(y + s)), int(s * .8), (g_, g_ * 1.01, g_ * 1.03), -1, cv2.LINE_AA); cv2.circle(c, (int(x + s * .8), int(y + s * .75)), int(s * .4), (min(1, g_ * 1.25),) * 3, -1, cv2.LINE_AA); x += 2 * s + 4
    for y in (H * .66, H * .83, H * .99):
        box(c, 0, y - 10, W, y, (.6, .6, .6), 1.); x = 4
        while x < W - 60: w = r.uniform(50, 86); h = r.uniform(70, 130); q = [hexc(v) for v in ('#c9ccd0', '#d9d9d4', '#c23a30', '#2f62a8', '#e6d9b0', '#9aa0a6')][r.integers(6)]; box(c, x, y - 10 - h, x + w, y - 10, q, .55); box(c, x - 4, y - 10 - h, x + w + 4, y - 4 - h, q * .8); x += w + 8
    return np.clip(cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA), 0, 1)
def signs(S=1024):
    """four tall ones (a quarter wide, five eighths high), under them six small ones"""
    im = Image.new('RGB', (S * 2, S * 2), '#777777'); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(LIB + 'LiberationSans-Bold.ttf', s); q, h = S // 2, int(S * 1.25)
    def fit(t, w, hh):
        s = 220
        while s > 10:
            b = d.textbbox((0, 0), t, font=F(s))
            if b[2] - b[0] <= w and b[3] - b[1] <= hh: return s, b
            s -= 2
        return s, b
    for i, (L, bg, ink) in enumerate((('KHÁCH|SẠN|HOTEL', '#8f1218', '#ffd23f'), ('PHỞ|BÚN|MIẾN', '#c4161c', '#ffffff'), ('PHOTO|COPY|IN ẤN', '#f4f2ea', '#1c4fa0'), ('NHÀ|NGHỈ', '#1c4fa0', '#ffffff'))):
        x = i * q; d.rectangle([x, 0, x + q - 1, h - 1], fill=bg); d.rectangle([x + 14, 14, x + q - 15, h - 15], outline=ink, width=6); T = L.split('|'); st = (h - 80) / len(T)
        for j, t in enumerate(T): s, b = fit(t, q - 70, st * .62); d.text((x + (q - b[2] - b[0]) / 2, 40 + st * j + (st - b[3] - b[1]) / 2), t, font=F(s), fill=ink)
    w2, h2 = S * 2 // 3, (S * 2 - h) // 2
    for i, (t, bg, ink) in enumerate((('CÀ PHÊ', '#3a2216', '#f1d9a8'), ('CẮT TÓC', '#1c4fa0', '#ffffff'), ('BIA HƠI', '#f3c51f', '#b3121b'), ('SỬA XE', '#f4f2ea', '#c4161c'), ('INTERNET', '#101820', '#5fe07a'), ('THUỐC', '#118a43', '#ffffff'))):
        x, y = (i % 3) * w2, h + (i // 3) * h2; d.rectangle([x, y, x + w2 - 1, y + h2 - 1], fill=bg); d.rectangle([x + 10, y + 10, x + w2 - 11, y + h2 - 11], outline=ink, width=5); s, b = fit(t, w2 - 70, h2 * .6); d.text((x + (w2 - b[2] - b[0]) / 2, y + (h2 - b[3] - b[1]) / 2), t, font=F(s), fill=ink)
    a = np.asarray(im.resize((S, S), Image.LANCZOS)).astype(np.float32) / 255; g = np.clip(.05 + .05 * noise(S, S, 61, 2, 1.3), 0, .3)[..., None]; return a * (1 - g) + .42 * g
def ngoi(S=1024, n=11):
    """small flat tiles with a round end, eleven across 1.2 m, each a little off its line: brown red under black moss"""
    r = np.random.default_rng(31); W = S / n; H = S / n; im = np.zeros((S, S, 3), np.float32); C_ = [hexc(c) for c in ('#7a4a3a', '#6b4336', '#84523f', '#5c3c32', '#8f5b46', '#6a5048')]
    for j in range(n + 1, -2, -1):
        for i in range(-1, n + 1):
            x = (i + .5 * (j % 2)) * W + r.normal(0, 1.5); k = np.random.default_rng((j % n) * 100 + (i % n) + 7); q = C_[k.integers(6)] * k.uniform(.72, 1.12); y = j * H
            for dx in (0,): cv2.rectangle(im, (int(x + 2), int(y - H)), (int(x + W - 2), int(y + H * .55)), q.tolist(), -1); cv2.ellipse(im, (int(x + W / 2), int(y + H * .55)), (int(W / 2 - 2), int(H * .42)), 0, 0, 180, q.tolist(), -1, cv2.LINE_AA); cv2.ellipse(im, (int(x + W / 2), int(y + H * .55)), (int(W / 2 - 1), int(H * .45)), 0, 0, 180, (q * .28).tolist(), 5, cv2.LINE_AA)
    m = np.clip(.45 + .38 * noise(S, S, 33, 2, 1.2), 0, .85)[..., None]; im = im * (1 - m) + np.array([.115, .118, .098]) * m; return np.clip(im * (1 + .10 * noise(S, S, 34, 30, .3))[..., None], 0, 1)
def hedge(S=1024):
    """small leaves close together, 1.6 m of them each way, dark between: a clipped hedge, a wall grown over, the trees of a yard"""
    r = np.random.default_rng(71); im = np.full((S, S, 3), (.030, .045, .018), np.float32); G_ = [hexc(c) for c in ('#46602a', '#547134', '#36491f', '#66823c', '#7c9246', '#3f5626', '#5c7a36')]; lump = noise(S, S, 72, 2, 1.5)
    for k in range(9000):
        x, y = r.uniform(0, S, 2); d = k / 9000.; l = r.uniform(15, 30); w = l * r.uniform(.30, .46); a = r.uniform(0, 360); c = G_[r.integers(7)] * r.uniform(.75, 1.2) * (.34 + .74 * d) * np.clip(1 + .22 * lump[int(y), int(x)], .55, 1.4)
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                if -40 < x + dx < S + 40 and -40 < y + dy < S + 40: cv2.ellipse(im, (int((x + dx) * 8), int((y + dy) * 8)), (int(l * 4), int(w * 4)), a, 0, 360, c.tolist(), -1, cv2.LINE_AA, 3)
    return im
ALL = dict(rain=rain, marks=marks, goods=goods, signs=signs, ngoi=ngoi, hedge=hedge)
if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hn/kit/tex'; os.makedirs(d, exist_ok=True); [save(d, n, f()) for n, f in ALL.items() if len(sys.argv) < 3 or n in sys.argv[2:]]; print({n: os.path.getsize(f'{d}/{n}.webp') // 1000 for n in ALL if os.path.exists(f'{d}/{n}.webp')}, 'kB')
