"""What the home at the third staircase wears, drawn after his pictures of 2008-2010: the veneers of the wall unit, the red wood of the settees, the floor's 30 cm tiles, mats, fabrics, newspapers, and one big sheet
('h3print') with everything small that is printed: the books' backs, the fronts of the players, the keyboards' panels, boxes, bags, labels. Nothing here is cut from a picture; no maker's name, no telephone number, no face.
    python3 stair3tex.py [name …]      (all, or only those whose function is named)"""
import sys, json, os, numpy as np, cv2
from tex import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
hx = lambda s: tuple(int(s.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
HERE = os.path.dirname(os.path.abspath(__file__)); FD = HERE + '/fonts/'; LIB = '/usr/share/fonts/truetype/liberation/'
FONTS = dict(cond=FD + 'barlow-condensed-700.ttf', thin=FD + 'barlow-condensed-400.ttf', lob=FD + 'lobster-400.ttf', slab=FD + 'alfa-slab-one-400.ttf', hand=FD + 'dancing-script-700.ttf', serif=LIB + 'LiberationSerif-Regular.ttf', serifb=LIB + 'LiberationSerif-Bold.ttf', serifi=LIB + 'LiberationSerif-Italic.ttf', sans=LIB + 'LiberationSans-Regular.ttf', sansb=LIB + 'LiberationSans-Bold.ttf', nar=LIB + 'LiberationSansNarrow-Bold.ttf')
_f = {}
def F(n, s): return _f.setdefault((n, s), ImageFont.truetype(FONTS[n], s))
def pil(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def arr(im): return np.asarray(im.convert('RGB')).astype(np.float32)
def big(w, h, k, draw, bg='#000000'):
    """drawn k times over and brought down: smooth edges"""
    im = Image.new('RGB', (w * k, h * k), hx(bg)); draw(ImageDraw.Draw(im), k, im); return im.resize((w, h), Image.LANCZOS)
def text_in(d, box, s, font, fill, anchor='mm', stroke=0, sfill=None, most=400):
    """the largest size at which the words fill the box"""
    x0, y0, x1, y1 = box; lo, hi = 4, most
    while lo < hi - 1:
        m = (lo + hi) // 2; b = d.textbbox((0, 0), s, font=F(font, m), stroke_width=stroke)
        if b[2] - b[0] <= x1 - x0 and b[3] - b[1] <= y1 - y0: lo = m
        else: hi = m
    b = d.textbbox((0, 0), s, font=F(font, lo), stroke_width=stroke); d.text(((x0 + x1) / 2 - (b[0] + b[2]) / 2 if anchor[0] == 'm' else x0 - b[0], (y0 + y1) / 2 - (b[1] + b[3]) / 2), s, font=F(font, lo), fill=fill, stroke_width=stroke, stroke_fill=sfill); return lo
def turned(w, h, s, font, fill, bg=None, pad=2, up=True):
    """words running up a book's back: a strip w wide, h high"""
    im = Image.new('RGBA', (h, w), (0, 0, 0, 0) if bg is None else (*hx(bg), 255)); d = ImageDraw.Draw(im); text_in(d, (pad, pad, h - pad, w - pad), s, font, (*hx(fill), 255)); return im.rotate(90 if up else -90, expand=True)
def flow(h, w, ang, n=26, seed=1, src=None, step=1.):
    """grain drawn out along a field of directions: noise averaged along each line"""
    s = noise(h, w, h // 2, w // 2, seed, False) if src is None else src; a = np.zeros((h, w), np.float32); c, q = np.cos(ang).astype(np.float32) * step, np.sin(ang).astype(np.float32) * step; y0, x0 = np.mgrid[0:h, 0:w].astype(np.float32)
    for sg in (1, -1):
        x, y = x0.copy(), y0.copy()
        for i in range(n): a += cv2.remap(s, x % w, y % h, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); dx = cv2.remap(c, x % w, y % h, cv2.INTER_NEAREST, borderMode=cv2.BORDER_WRAP); dy = cv2.remap(q, x % w, y % h, cv2.INTER_NEAREST, borderMode=cv2.BORDER_WRAP); x = x + sg * dx; y = y + sg * dy
    a = (a - a.min()) / np.ptp(a); lo, hi = np.percentile(a, (2, 98)); return np.clip((a - lo) / (hi - lo), 0, 1).astype(np.float32)
def ramp(k, *cs):
    k = np.clip(k, 0, 1) * (len(cs) - 1); i = np.clip(k.astype(int), 0, len(cs) - 2); C = np.array([hexc(c) for c in cs]); f = (k - i)[..., None]; return C[i] * (1 - f) + C[i + 1] * f
# ─────────────────────────────────────────────── the woods
def veneer():
    """the television's bay: orange-brown burr, soft dark clouds, short flames in it (his pictures 030, 034 of 12/9/2010); 0.9 m a side"""
    S = 1024; big_ = fbm(S, S, 3, 3, 21, 4, .5); an = (fbm(S, S, 5, 5, 22, 4, .55) - .5) * 8 + 1.2; src = cv2.GaussianBlur(noise(S, S, 170, 170, 25), (0, 0), 1.2); l1 = flow(S, S, an, 10, 23, src, 2.); cl = np.clip((fbm(S, S, 9, 8, 26, 5, .6) - .5) * 1.8 + .5, 0, 1); mo = np.clip((warp(fbm(S, S, 44, 40, 28, 3, .55), (l1 - .5) * 26, (cl - .5) * 30) - .5) * 1.5 + .5, 0, 1)
    st = noise(S, S, 7, 300, 27) * .6 + noise(S, S, 14, 120, 29) * .4; k = .5 + .62 * (.60 * cl + .10 * l1 + .16 * mo + .30 * (big_ - .5) - .43) + .26 * (st - .5); c = ramp((k - .16) / .74, '#5a2a0d', '#7f4214', '#99561b', '#ad6a26', '#c08236'); save('h3burr', c, 86)
    # the straight doors, the sides, the drawers: broad bands of orange and of a purplish brown along the grain (the picture's x), here and there a ripple across it
    H, W = 768, 1024; y, x = np.mgrid[0:H, 0:W].astype(np.float32); bend = (fbm(H, W, 3, 2, 31, 3) - .5) * 86; yy = y + bend; b = cv2.GaussianBlur(warp(noise(H, W, 13, 2, 38), 0, bend), (0, 0), 5) * .62 + warp(noise(H, W, 34, 2, 39), 0, bend) * .38; b = np.clip((b - .5) * 1.7 + .5, 0, 1); fine = warp(noise(H, W, 260, 5, 33), 0, bend); mid = warp(noise(H, W, 90, 3, 34), 0, bend); rip = np.sin(2 * np.pi * (x + (fbm(H, W, 5, 5, 35, 3) - .5) * 210) / W * 30) * .5 + .5; rip = rip * np.clip((fbm(H, W, 4, 4, 36, 3) - .46) * 3., 0, 1); cl = np.clip((fbm(H, W, 7, 6, 37, 4) - .5) * 1.6 + .5, 0, 1)
    mott = np.clip((warp(noise(H, W, 34, 70, 32), 0, bend) - .5) * 1.5 + .5, 0, 1); k = .5 + .46 * (.40 * b + .30 * cl - .35) + .20 * (fine - .5) + .22 * (mid - .5) + .10 * (rip - .2) + .17 * (mott - .5); c = ramp((k - .16) / .70, '#5e2c11', '#7c4117', '#96541d', '#a96724', '#ba7a33'); save('h3door', c, 86)
    c = wood(256, 1024, '#9c5722', '#6a3411', '#c4833a', 41, (1.2, .3), 11, .3, .5, .4); c *= (.93 + .14 * noise(256, 1024, 2, 9, 42))[..., None]; save('h3rim', c, 86)
    c = wood(512, 1024, '#5e2213', '#3f140b', '#7c3420', 43, (1.2, .6), 10, .35, .8, .45); c *= (.92 + .16 * fbm(512, 1024, 3, 4, 44, 3))[..., None]; save('h3set', c, 84)
def floor():
    """pink-beige tiles, fine grains in the glaze, the joint 3 mm, darker, whitened here and there (047)"""
    S = 1024; k, e, r, u, v = tiles(S, S, 4, 4, 3, 11); f = fbm(S, S, 18, 18, 12, 4, .6); g = noise(S, S, 480, 480, 13, False); g2 = noise(S, S, 230, 230, 14); c = ramp(np.clip(.42 + .5 * (f - .5) + (r[..., 0] - .5) * .22 + (g - .5) * .26 + (g2 - .5) * .18, 0, 1), '#c3a693', '#d0b5a3', '#dcc4b4'); w = np.clip((noise(S, S, 13, 13, 15) - .60) * 5, 0, 1); j = mix(hexc('#80705f')[None, None], hexc('#d5cbbd')[None, None], w); c = np.where((e < 0)[..., None], j, mix(c * .90, c, np.clip(e / 2.2, 0, 1))); save('h3tile', c, 88); save('h3tile_n', normal(np.clip(e, 0, 4) * .7, .5), 86)
def mats_():
    S = 1024; y, x = np.mgrid[0:S, 0:S].astype(np.float32); n = 118; i = np.floor(x / S * n).astype(int); u = (x / S * n) % 1; r = np.random.default_rng(31).random(n); f = noise(S, S, 5, 354, 32); c = ramp(np.clip(.30 + .30 * r[i % n] + .5 * (f - .3), 0, 1), '#a98f4e', '#c6ac69', '#dac68c'); c *= (.52 + .48 * np.clip(np.sin(u * np.pi) * 2.0, 0, 1))[..., None]
    for q in range(10):
        for d in (0, 14): yy = int((q + .4) * S / 10 + d); s = ((np.arange(S) // 6) % 2 == 0); c[yy:yy + 4, s] = c[yy:yy + 4, s] * .2 + hexc('#6a3f1c') * .8; c[yy + 4:yy + 6] *= .8
    save('h3mat', c, 80); save('h3mat_n', normal(np.clip(np.sin(u * np.pi) * 3, 0, 1.6) * 2, .6), 80)
    # the sedge mats: thin rushes over strings, their edge bound in bands of red, green and dark blue
    S = 512; y, x = np.mgrid[0:S, 0:S].astype(np.float32); r = np.random.default_rng(33).random((128, 32)); a = r[(y / 4).astype(int) % 128, ((x + 8 * ((y / 4).astype(int) % 2)) / 16).astype(int) % 32]; w = np.abs(np.sin((x + 8 * ((y / 4).astype(int) % 2)) / 16 * np.pi)) ** .4 * np.abs(np.sin(y / 4 * np.pi + .4)) ** .3; c = ramp(.15 + .7 * a, '#8f7440', '#b59a5e', '#cdb67c') * (.55 + .45 * w)[..., None]; e = np.clip((x - S * .86) / 3, 0, 1); bd = (((x + y * .5) // 9).astype(int)) % 4; b = np.array([hexc(q) for q in ('#b8322a', '#2f7a42', '#263a6a', '#c8a83a')])[bd]; c = mix(c, b * (.7 + .3 * w)[..., None], e); save('h3sedge', c, 80)
# ─────────────────────────────────────────────── cloth
def cloth_():
    """the cushion under the keyboard: red chintz with yellow peonies, teal leaves and a peacock's tail (039, 044); the pillow on the bed: red, white and blue flowers (003); the check of the folding mattress (050, 052)"""
    S = 768; g = np.random.default_rng(6); im = Image.new('RGB', (S * 3, S * 3), hx('#b3202a')); d = ImageDraw.Draw(im); at = [(a, b) for a in (0, S, 2 * S) for b in (0, S, 2 * S)]
    def leaf(x, y, L, an, c, c2):
        t = np.linspace(0, np.pi, 9); p = np.r_[np.c_[np.cos(t) * L / 2, np.sin(t) * L * .20], np.c_[-np.cos(t) * L / 2, -np.sin(t) * L * .17]]; R_ = np.array([[np.cos(an), -np.sin(an)], [np.sin(an), np.cos(an)]]); p = p @ R_.T
        for a, b in at: q = [(x + a + v[0], y + b + v[1]) for v in p]; d.polygon(q, fill=hx(c)); d.line([q[0], q[9]], fill=hx(c2), width=3); [d.line([(x + a + np.cos(an) * L * s, y + b + np.sin(an) * L * s), (x + a + np.cos(an) * L * (s + .12) - np.sin(an) * L * .13 * k_, y + b + np.sin(an) * L * (s + .12) + np.cos(an) * L * .13 * k_)], fill=hx(c2), width=2) for s in (-.3, -.1, .1) for k_ in (1, -1)]
    def tail(x, y, r):
        for a, b in at:
            for q in range(6, 0, -1):
                for t in np.linspace(.2, 2.9, 4 + q * 2): X, Y = x + a + r * q / 6 * np.cos(t), y + b + r * q / 6 * np.sin(t); k = 4 + q * 3.1; d.ellipse((X - k, Y - k, X + k, Y + k), fill=hx('#3f9a86' if q % 2 else '#5fb08c')); d.ellipse((X - k * .62, Y - k * .5, X + k * .62, Y + k * .74), fill=hx('#e6d25a')); d.ellipse((X - k * .3, Y - k * .16, X + k * .3, Y + k * .44), fill=hx('#2a6a9a'))
    def peony(x, y, r, cs):
        for a, b in at:
            for ring, n, c in ((1., 9, cs[0]), (.74, 8, cs[1]), (.48, 6, cs[2]), (.24, 4, cs[3])):
                for i in range(n): t = i * 2 * np.pi / n + ring * 5; X, Y = x + a + r * ring * .66 * np.cos(t), y + b + r * ring * .6 * np.sin(t); k = r * .36 * (.55 + .45 * ring); d.ellipse((X - k * 1.1, Y - k, X + k * 1.1, Y + k), fill=hx(c)); d.arc((X - k * 1.1, Y - k, X + k * 1.1, Y + k), np.degrees(t) - 70, np.degrees(t) + 70, fill=hx(cs[1] if ring > .8 else cs[0]), width=3)
    for _ in range(62): leaf(*g.uniform(0, S, 2), g.uniform(80, 180), g.uniform(0, 6.3), *(('#2f8a86', '#a8d8c0'), ('#5aa07a', '#d8e8a0'), ('#1f6a72', '#8fc8b8'))[g.integers(3)])
    tail(600, 130, 170); [peony(*q) for q in ((170, 180, 112, ('#e08a2a', '#f0c03a', '#f6dc6a', '#fbeeb0')), (430, 470, 124, ('#d8702a', '#f0b83a', '#f8e07a', '#fdf2c0')), (130, 580, 92, ('#d85a7a', '#f0a0b0', '#f8d0d4', '#fdf0ec')), (670, 620, 96, ('#e8a03a', '#f4cc4a', '#f8e488', '#fdf4cc')), (360, 700, 62, ('#d85a7a', '#f0a0b0', '#f8d0d4', '#fdf0ec')), (380, 60, 66, ('#e08a2a', '#f0c03a', '#f6dc6a', '#fbeeb0')), (700, 380, 60, ('#d85a7a', '#f0a0b0', '#f8d0d4', '#fdf0ec')))]
    a = arr(im)[S:2 * S, S:2 * S] * (.90 + .16 * fbm(S, S, 50, 50, 7, 3)[..., None]); save('h3pillow', a, 80)
    im = Image.new('RGB', (S * 3, S * 3), hx('#a91a24')); d = ImageDraw.Draw(im); g = np.random.default_rng(5); [leaf(*g.uniform(0, S, 2), g.uniform(60, 110), g.uniform(0, 6.3), *(('#3f7a4a', '#9ac08a'), ('#2f6a5a', '#8ab8a0'))[g.integers(2)]) for _ in range(40)]; [peony(*g.uniform(0, S, 2), g.uniform(34, 62), (('#d8c8cc', '#efe4e4', '#f8f2ee', '#e8c65a'), ('#3a68b0', '#6a98d0', '#a8c8e8', '#f0e0a0'), ('#e0a0b0', '#f0c8d0', '#faeae8', '#e8c65a'))[g.integers(3)]) for _ in range(26)]; a = arr(im)[S:2 * S, S:2 * S] * (.90 + .16 * fbm(S, S, 50, 50, 8, 3)[..., None]); save('h3redfl', a, 78)
    # the check, 0.62 m a repeat
    S = 992; c = np.full((S, S, 3), hexc('#e3c9a2'), np.float32); lay = np.zeros((S, S, 3), np.float32); X = np.arange(S)
    def band(a, w, col, k):
        q = (X >= a) & (X < a + w); c[q] = c[q] * (1 - k) + hexc(col) * k; c[:, q] = c[:, q] * (1 - k) + hexc(col) * k
    [band(a, 172, '#d9793a', .42) for a in (60, 560)]; [band(a, 150, '#dbe6da', .50) for a in (330, 826)]; [band(a, 26, '#a48a5c', .55) for a in (252, 296, 750, 794)]; [band(a + i * 17, 7, '#f1efe2', .7) for a in (256, 756) for i in range(4)]; [band(a, 4, '#d4402f', .75) for a in (120, 132, 640, 652, 400, 412)]; [band(a, 14, '#d88f90', .35) for a in (490, 26, 520)]; c *= (.93 + .10 * noise(S, S, 330, 330, 51, False) + .05 * noise(S, S, 4, 4, 52))[..., None]; save('h3plaid', c, 80)
# ─────────────────────────────────────────────── newspapers
SAY = ('Sáng nay, trên khắp các tuyến phố của thủ đô, người dân đã dậy từ sớm để quét dọn ngõ xóm, treo cờ và chăng đèn trước cửa nhà. ', 'Ven hồ, các cụ già vẫn tập dưỡng sinh như mọi ngày, trẻ con theo mẹ đi mua hoa, hàng quán mở cửa đón khách quen. ', 'Theo kế hoạch của thành phố, nhiều đoạn vỉa hè được lát lại, cây xanh được cắt tỉa, các công viên mở thêm lối đi bộ. ', 'Mùa thu Hà Nội về cùng hương cốm và gió heo may, những gánh hàng rong lại nối nhau trên phố nhỏ. ', 'Các em học sinh bước vào năm học mới với nhiều niềm vui, nhà trường sửa sang lớp học và sân chơi. ', 'Giá rau xanh tại các chợ hôm nay không đổi, cá và thịt về nhiều hơn tuần trước, sức mua tăng nhẹ. ')
def halftone(kind, w, h, g):
    """a small grey picture: a lake with its tower, a street, a roof, a boat: nobody in it"""
    S = 3; W, H = w * S, h * S; y, x = np.mgrid[0:H, 0:W].astype(np.float32); a = 205 - 70 * (y / H) + 26 * (fbm(H, W, 3, 4, int(g.integers(9999)), 4) - .5); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); hz = H * g.uniform(.5, .66)
    if kind == 0: d.rectangle((0, hz, W, H), fill=120); [d.line((0, hz + i * i * .9, W, hz + i * i * .9 + 2), fill=150 if i % 2 else 100, width=2) for i in range(1, 14)]; cx = W * .55; [d.rectangle((cx - b * W, hz - t * H, cx + b * W, hz - t0 * H), fill=v) for b, t, t0, v in ((.13, .10, 0, 70), (.10, .22, .10, 95), (.07, .32, .22, 80), (.035, .40, .32, 60))]; [d.ellipse((W * u - r, hz - r * .8, W * u + r, hz + 4), fill=45) for u, r in zip(g.uniform(0, 1, 9), g.uniform(.05, .10, 9) * W)]
    elif kind == 1:
        px = 0
        while px < W: q = W * g.uniform(.08, .2); t = H * g.uniform(.12, .42); v = int(g.uniform(70, 170)); d.rectangle((px, t, px + q, H * .78), fill=v); [d.rectangle((px + q * a_, t + H * b_, px + q * (a_ + .22), t + H * (b_ + .07)), fill=max(20, v - 55)) for a_ in (.15, .6) for b_ in np.arange(.05, .5, .13)]; px += q
        d.polygon([(0, H), (W, H), (W * .7, H * .74), (W * .3, H * .74)], fill=105); [d.ellipse((W * u - 9, H * v, W * u + 9, H * v + 22), fill=35) for u, v in zip(g.uniform(.1, .9, 14), g.uniform(.72, .9, 14))]
    elif kind == 2: d.rectangle((0, hz, W, H), fill=95); [d.polygon([(W * (.5 - s), hz - H * t), (W * (.5 + s), hz - H * t), (W * (.5 + s * .8), hz - H * (t + .13)), (W * (.5 - s * .8), hz - H * (t + .13))], fill=v) for s, t, v in ((.42, .12, 45), (.30, .30, 60))]; d.rectangle((W * .2, hz - H * .14, W * .8, hz + H * .1), fill=140); [d.rectangle((W * u, hz - H * .12, W * u + W * .03, hz + H * .1), fill=60) for u in np.linspace(.22, .74, 7)]
    else: d.rectangle((0, hz, W, H), fill=135); [d.arc((W * u, hz + H * v, W * u + 60, hz + H * v + 12), 200, 340, fill=170, width=3) for u, v in zip(g.uniform(0, .9, 40), g.uniform(0, .45, 40))]; d.polygon([(W * .25, hz + H * .08), (W * .78, hz + H * .08), (W * .68, hz + H * .2), (W * .33, hz + H * .2)], fill=40); d.polygon([(W * .5, hz + H * .06), (W * .5, H * .1), (W * .72, hz + H * .02)], fill=75)
    return im.resize((w, h), Image.LANCZOS)
def news():
    """two sheets, each opened out (0.80 × 0.57 m), made of words of our own; dull grey paper, headlines, a blue band for the city's thousand years (9/2010)"""
    W, H = 1440, 1026; g = np.random.default_rng(41); out = []
    HL = (('Thủ đô rộn ràng những ngày tháng Chín', 'Chợ quê ngày giáp Tết Trung thu', 'Giá rau xanh không đổi', 'Thời tiết hôm nay'), ('Trồng thêm cây xanh ven các hồ', 'Nhớ một thời tàu điện leng keng', 'Quà sáng của người Hà Nội', 'Thư bạn đọc'), ('Sách mới cho mùa khai trường', 'Gìn giữ nghề làm cốm làng Vòng', 'Phim hay trong tuần', 'Truyện ngắn'), ('Đêm hội trăng rằm của các em nhỏ', 'Nước sạch về với xóm nhỏ ven sông', 'Làm đèn ông sao', 'Em vẽ tranh'))
    for s in range(2):
        im = Image.new('RGB', (W, H), hx('#d3d2ca')); d = ImageDraw.Draw(im); ink = hx('#2c2c30')
        for p in range(2):
            x0 = 34 + p * W // 2; pw = W // 2 - 62; y = 24; k = s * 2 + p; d.text((x0 if p == 0 else x0 + pw, y), str(k * 2 + 2), font=F('serifb', 34), fill=ink, anchor='la' if p == 0 else 'ra'); d.text((x0 + pw / 2, y + 12), ('THỜI SỰ', 'ĐỜI SỐNG', 'VĂN HÓA', 'THIẾU NHI')[k], font=F('sans', 20), fill=hx('#55565c'), anchor='ma'); d.line((x0, y + 42, x0 + pw, y + 42), fill=ink, width=2); y = 76; first = True; nth = 0
            if k == 1: d.rectangle((x0 + pw - 34, y, x0 + pw, H - 40), fill=hx('#2f7fb8')); t = Image.new('RGBA', (H - 40 - y, 34), (0, 0, 0, 0)); text_in(ImageDraw.Draw(t), (20, 4, H - 60 - y, 30), '1000 NĂM THĂNG LONG – HÀ NỘI     1000 NĂM THĂNG LONG – HÀ NỘI', 'cond', (*hx('#e6ecee'), 255)); t = t.rotate(90, expand=True); im.paste(t, (x0 + pw - 34, y), t); pw -= 46
            n = 4; gap = 12; cw = (pw - gap * (n - 1)) // n
            while y < H - 120:
                h = int(g.uniform(250, 420)) if first else min(int(g.uniform(190, 330)), H - 36 - y); title = HL[k][min(nth, 3)]; nth += 1; f = F('cond', 46 if first else 31); words = title.split(); line = ''; yy = y
                for w_ in words + ['\0']:
                    if w_ == '\0' or d.textlength((line + ' ' + w_).strip(), font=f) > pw * (.96 if first else .74): d.text((x0, yy), line, font=f, fill=hx('#1d5f9a') if (k == 3 and first) else ink); yy += 48 if first else 33; line = w_ if w_ != '\0' else ''
                    else: line = (line + ' ' + w_).strip()
                yy += 14 if first else 9; pic = None
                if first or g.random() < .55: c0 = int(g.integers(0, n - 1)); ph = min(int(g.uniform(110, 190)), y + h - yy - 24); pic = (c0, 2, ph) if ph > 60 else None
                if pic: q = halftone((k + (0 if first else 2)) % 4, cw * 2 + gap, pic[2], g); im.paste(Image.merge('RGB', [q.point(lambda v: int(v * .92))] * 3), (x0 + pic[0] * (cw + gap), yy))
                txt = ' '.join(SAY[(k + i + int(g.integers(6))) % 6] for i in range(9)).split(); it = 0; fb = F('serif', 11)
                for c in range(n):
                    ty = yy + (pic[2] + 8 if pic and pic[0] <= c < pic[0] + 2 else 0)
                    while ty < y + h - 16:
                        ln = ''
                        while d.textlength(ln + ' ' + txt[it % len(txt)], font=fb) < cw: ln += ' ' + txt[it % len(txt)]; it += 1
                        d.text((x0 + c * (cw + gap), ty), ln.strip(), font=fb, fill=hx('#4a4a4e')); ty += 12
                y += h; first = False; d.line((x0, y - 6, x0 + pw, y - 6), fill=hx('#77777a'), width=1)
        a = arr(im); f_ = fbm(H, W, 5, 7, 43 + s, 4); cr = np.minimum(np.abs(np.arange(W) - W / 2) / 5, 1); cv = np.minimum(np.abs(np.arange(H) - H / 2) / 4, 1); a = a * (.93 + .10 * f_)[..., None] * (.86 + .14 * cr)[None, :, None] * (.92 + .08 * cv)[:, None, None]; out.append(a)
    save('h3news', np.concatenate(out), 66)
# ─────────────────────────────────────────────── what hangs on the walls
def pictures():
    """a street under blue-leaved trees, the light falling into it from its end, people with shoulder poles: a scene of our own in the manner of the pictures sold in Hàng Trống"""
    S = 512; g = np.random.default_rng(61); y, x = np.mgrid[0:S, 0:S].astype(np.float32); r = np.hypot((x - 215) / 1.0, (y - 250) / 1.25); c = ramp(np.clip(1.25 - r / 250, 0, 1), '#3a2416', '#7a5a2a', '#c9a03a', '#f0dc8a', '#fbf6e6'); sky_ = np.clip((250 - y) / 190, 0, 1); c = mix(c, ramp(np.clip(.4 + fbm(S, S, 5, 5, 62, 4) * .9 - .3, 0, 1), '#7fb0dc', '#c4dcec', '#f4f2ea'), sky_ * np.clip((r - 40) / 160, 0, 1)); im = pil(c); d = ImageDraw.Draw(im)
    d.polygon([(330, 96), (512, 40), (512, 392), (330, 330)], fill=hx('#d9b04a')); d.polygon([(330, 96), (512, 40), (512, 58), (330, 110)], fill=hx('#f2ead2')); d.polygon([(330, 214), (512, 206), (512, 240), (330, 238)], fill=hx('#a8842a')); d.polygon([(330, 238), (512, 240), (512, 392), (330, 330)], fill=hx('#4a2c1a'))
    for i, u in enumerate((.10, .32, .56, .82)): X = 330 + 182 * u; k = 1 + u * .6; Y = 160 - 20 * u; d.rectangle((X - 9 * k, Y, X + 9 * k, Y + 40 * k), fill=hx('#4a3a34')); d.pieslice((X - 9 * k, Y - 9 * k, X + 9 * k, Y + 9 * k), 180, 360, fill=hx('#4a3a34')); d.rectangle((X - 11 * k, Y + 40 * k, X + 11 * k, Y + 44 * k), fill=hx('#f2ead2'))
    dab = lambda n, cx, cy, sx, sy, cs, rr: [d.ellipse((a - q, b - q * .55, a + q, b + q * .55), fill=tuple(int(np.clip(v + g.normal(0, 10), 0, 255)) for v in hx(cs[g.integers(len(cs))]))) for a, b, q in zip(g.normal(cx, sx, n), g.normal(cy, sy, n), g.uniform(*rr, n))]
    d.line([(110, 400), (104, 250), (126, 130)], fill=hx('#4a3a30'), width=13); d.line([(300, 340), (304, 220), (292, 150)], fill=hx('#5a463a'), width=8); dab(560, 110, 120, 78, 62, ('#2f6fb8', '#4f90d0', '#86bce4', '#c4e0f0', '#24578f'), (4, 12)); dab(330, 300, 130, 48, 46, ('#4f90d0', '#86bce4', '#d8ecf4', '#3a78bc'), (3, 9)); dab(300, 215, 420, 170, 40, ('#e8c85a', '#c99a3a', '#7a4f26', '#f0dc9a'), (6, 20))
    for X, Y, k, c1, c2 in ((160, 372, 1.15, '#8a2a30', '#e8dcc8'), (215, 362, .95, '#4a7fb0', '#d8e4ec'), (262, 384, 1.25, '#e0d4c0', '#3a4a6a'), (350, 392, 1.35, '#b8322c', '#2a2a30'), (428, 402, 1.3, '#3f6a5a', '#4a3a34'), (60, 396, 1.2, '#c8763a', '#3a2c28')):
        d.ellipse((X - 11 * k, Y - 34 * k, X + 11 * k, Y + 8 * k), fill=hx(c1)); d.polygon([(X - 9 * k, Y + 2 * k), (X + 9 * k, Y + 2 * k), (X + 7 * k, Y + 40 * k), (X - 7 * k, Y + 40 * k)], fill=hx(c2)); d.polygon([(X - 16 * k, Y - 34 * k), (X + 16 * k, Y - 34 * k), (X, Y - 50 * k)], fill=hx('#efe6cf')); d.ellipse((X - 14 * k, Y + 38 * k, X + 26 * k, Y + 46 * k), fill=hx('#6a4a24'))
    for X, Y in ((215, 362), (428, 402)): d.line([(X - 44, Y - 14), (X, Y - 26), (X + 46, Y - 12)], fill=hx('#5a3a20'), width=4); [d.pieslice((a - 15, Y - 6, a + 15, Y + 26), 0, 180, fill=hx('#b8863a')) for a in (X - 44, X + 46)]
    a = arr(im); st = flow(S, S, (fbm(S, S, 6, 6, 63, 3) - .5) * 7, 9, 64); save('h3paint', a * (.88 + .20 * st)[..., None], 80)
    # over the settee: a city by a river at dusk
    W, H = 560, 480; y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = ramp(y / H * 1.35, '#2c3f8a', '#5a5aa8', '#a878a0', '#dc9a78', '#eebf84', '#7a6a88'); im = pil(c); d = ImageDraw.Draw(im); g = np.random.default_rng(65); hz = 330
    for layer, (n, lo, hi, col) in enumerate(((40, 30, 95, '#6f6288'), (30, 40, 150, '#4a4468'), (24, 24, 100, '#2c2a44'))):
        for _ in range(n):
            X, w, h = g.uniform(-20, W), g.uniform(10, 32), g.uniform(lo, hi); d.rectangle((X, hz - h, X + w, hz), fill=hx(col))
            if layer: [d.rectangle((X + 3 + i * 5, hz - h + 4 + j * 7, X + 5 + i * 5, hz - h + 7 + j * 7), fill=hx('#f6d88a' if g.random() < .7 else '#e8f0f4')) for i in range(int((w - 4) // 5)) for j in range(int((h - 6) // 7)) if g.random() < .42]
    a = arr(im); w_ = np.clip((y - hz) / 4, 0, 1); ref = a[np.clip((2 * hz - y).astype(int), 0, H - 1), x.astype(int)]; ref = cv2.blur(ref, (3, 41)); rp = noise(H, W, 90, 12, 66); a = mix(a, ref * (.55 + .5 * rp)[..., None] * np.array([.75, .8, 1.05]), w_); im = pil(a); d = ImageDraw.Draw(im); [d.line([(0, 448 + i * 7), (W, 410 + i * 9)], fill=hx(q), width=2) for i, q in enumerate(('#e8f2fa', '#7fb8ec', '#3f78c8', '#a8d0f0'))]; save('h3paint2', arr(im), 80)
    # certificates: the frame of a citation, its lines left as strokes
    def cert(name, title, bg, bd):
        W, H = 640, 460; im = Image.new('RGB', (W, H), hx(bg)); d = ImageDraw.Draw(im); d.rectangle((14, 14, W - 15, H - 15), outline=hx(bd[0]), width=14); [d.ellipse((a - 5, b - 5, a + 5, b + 5), fill=hx(bd[1])) for a in range(21, W - 14, 14) for b in (21, H - 22)]; [d.ellipse((a - 5, b - 5, a + 5, b + 5), fill=hx(bd[1])) for b in range(21, H - 14, 14) for a in (21, W - 22)]; d.rectangle((36, 36, W - 37, H - 37), outline=hx(bd[1]), width=2)
        d.ellipse((W / 2 - 27, 46, W / 2 + 27, 100), fill=hx('#c8322c'), outline=hx('#d8a43a'), width=4); d.polygon([(W / 2 + 14 * np.cos(np.radians(-90 + i * 144)), 73 + 14 * np.sin(np.radians(-90 + i * 144))) for i in range(5)], fill=hx('#f0c840')); d.text((W / 2, 128), 'CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', font=F('serifb', 17), fill=hx('#3a3a40'), anchor='mm'); d.text((W / 2, 148), 'Độc lập – Tự do – Hạnh phúc', font=F('serifi', 16), fill=hx('#3a3a40'), anchor='mm'); d.text((W / 2, 196), title, font=F('serifb', 50), fill=hx('#b82a26'), anchor='mm'); g = np.random.default_rng(71)
        for i, y_ in enumerate(range(246, 366, 24)): w = g.uniform(200, 430); X = W / 2 - w / 2; [d.line((X + a, y_, X + a + b, y_), fill=hx('#6a6a72'), width=3) for a, b in zip(np.arange(0, w, 34), g.uniform(14, 28, 40))]
        d.ellipse((424, 338, 512, 426), outline=hx('#c8423a'), width=5); d.ellipse((440, 354, 496, 410), outline=hx('#c8423a'), width=2); d.line([(410, 396), (450, 372), (470, 404), (520, 366), (566, 384)], fill=hx('#3a4a9a'), width=4, joint='curve'); save(name, arr(im), 80)
    cert('h3cert', 'GIẤY KHEN', '#efe8cd', ('#c8963a', '#e8cc7a')); cert('h3cert2', 'BẰNG KHEN', '#ecdca0', ('#b8322a', '#e8c23a'))
    # the calendar: a night sky over a paper boat on water
    W, H = 420, 700; y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = ramp(y / H * 1.25, '#1c2f86', '#2f58b4', '#4f90c8', '#7ab88a', '#5a9a6a'); im = pil(c); d = ImageDraw.Draw(im); g = np.random.default_rng(72); [d.ellipse((a - r, b - r, a + r, b + r), fill=hx('#f4f2e0')) for a, b, r in zip(g.uniform(10, W - 10, 80), g.uniform(60, 330, 80), g.uniform(.8, 3.6, 80))]; d.ellipse((280, 90, 350, 160), fill=hx('#f6eec0')); d.ellipse((262, 82, 332, 152), fill=hx('#2649a4')); [d.arc((X, Y, X + 60, Y + 16), 200, 340, fill=hx('#d8eef0'), width=3) for X, Y in zip(g.uniform(0, 380, 26), g.uniform(370, 450, 26))]; d.polygon([(110, 350), (310, 350), (262, 400), (158, 400)], fill=hx('#f4f0e4')); d.polygon([(210, 262), (268, 350), (152, 350)], fill=hx('#ffffff')); d.polygon([(210, 262), (268, 350), (210, 350)], fill=hx('#dcd8cc')); d.text((W / 2, 36), 'Chúc mừng năm mới', font=F('lob', 34), fill=hx('#f0d25a'), anchor='mm')
    for m in range(6):
        ox, oy = 24 + (m % 3) * 128, 470 + (m // 3) * 112; d.rectangle((ox, oy, ox + 116, oy + 104), fill=hx('#f6f4ee')); d.text((ox + 58, oy + 10), f'THÁNG {m + 1}', font=F('cond', 14), fill=hx('#b83a30'), anchor='mm'); [d.text((ox + 12 + (i % 7) * 15.4, oy + 27 + (i // 7) * 16), str(i + 1), font=F('cond', 12), fill=hx('#b83a30' if i % 7 == 6 else '#3a3a44'), anchor='mm') for i in range(30)]
    save('h3cal', arr(im), 80)
    # the pane in the door's upper half: brown behind the glass, cream iron before it stands as shapes (stair3.py); here only the glass
    S = 256; c = ramp(np.clip(.3 + .5 * fbm(S, S, 3, 3, 95, 3), 0, 1), '#241309', '#3a2010', '#523018'); save('h3pane', c, 70)
def stain():
    """marks laid over paint: soot over the shelf where incense is burnt, damp under the beam (016); a black that fades out"""
    S = 256; y, x = np.mgrid[0:S, 0:S].astype(np.float32); u, v = (x - S / 2) / (S / 2), (y - S / 2) / (S / 2); r = np.hypot(u, v * 1.25); n = fbm(S, S, 6, 6, 96, 4); a = np.clip(1.05 - r * 1.25 + (n - .5) * .7, 0, 1) ** 1.6; out = np.dstack([np.full((S, S), 58), np.full((S, S), 34), np.full((S, S), 16), a * 215]).astype(np.float32); save('h3soot', out, 80)
    st = np.clip((fbm(S, S, 5, 3, 97, 5) - .47) * 3.2, 0, 1) * np.clip(1 - np.abs(v) ** 3, 0, 1) * np.clip(1 - np.abs(u) ** 4, 0, 1); rim = np.clip(1 - np.abs(st - .35) / .12, 0, 1) * np.clip(1 - np.maximum(np.abs(u), np.abs(v)) ** 6, 0, 1); out = np.dstack([np.full((S, S), 126), np.full((S, S), 104), np.full((S, S), 62), (st * 26 + rim * 34)]).astype(np.float32); save('h3damp', out, 80)
def basket():
    """the blue baskets: a wall of six-sided holes (039, 046)"""
    S = 256; y, x = np.mgrid[0:S, 0:S].astype(np.float32); nx, ny = 8, 6; X, Y = x / S * nx, y / S * ny; row = np.floor(Y); X = X + .5 * (row % 2); u, v = X % 1 - .5, Y % 1 - .5; h = np.maximum(np.abs(u) * 1.0, np.abs(u) * .5 + np.abs(v) * .92); a = np.where(h < .40, 0, 255); save('h3bask', np.dstack([np.full((S, S), 255)] * 3 + [a]).astype(np.float32), 90)
    S = 64; y, x = np.mgrid[0:S, 0:S].astype(np.float32); u, v = (x / 8) % 1 - .5, (y / 8) % 1 - .5; c = np.where(np.hypot(u, v)[..., None] < .30, .34, 1.) * np.ones(3) * 255; save('h3dots', c, 90)
# ─────────────────────────────────────────────── the one sheet of small printed things
SHEET = {}
def on(name): return lambda f: SHEET.setdefault(name, f)
PX = 2.                                                                                        # texels a millimetre, unless said
def spine(w, h, base, words, fc, bands=(), font='cond', num=None, foot=None, up=True, pad=.10):
    im = Image.new('RGB', (w, h), hx(base)); d = ImageDraw.Draw(im); [d.rectangle((0, h * a, w, h * b), fill=hx(c)) for a, b, c in bands]; t = turned(max(6, w - 4), int(h * (1 - 2 * pad)), words, font, fc, up=up); im.paste(t, (2, int(h * pad)), t)
    if num: d.text((w / 2, h * .955), num, font=F('cond', max(9, int(w * .62))), fill=hx(foot or fc), anchor='mm')
    d.line((0, 0, 0, h), fill=tuple(int(v * .55) for v in hx(base))); d.line((w - 1, 0, w - 1, h), fill=tuple(int(v * .7) for v in hx(base))); return im
BOOKS = []                                                                                     # what stands in the row, left to right: (width in metres, height in metres), set with the picture
@on('row')
def row_():
    """the comics' backs, 0.545 m of them (033, 034)"""
    H = 352; g = np.random.default_rng(3); L = [('w', 'TRUYỆN KIỀU', '#f1eee6', '#c03a3a')] + [('s', 'TÂY DU KÝ', i) for i in range(1, 11)] + [('p', 'TRUYỆN TRANH THIẾU NHI', i) for i in range(1, 9)] + [('w', 'KỂ CHUYỆN DANH NHÂN', '#b99a66', '#5a3a1c'), ('w', 'KỂ CHUYỆN DANH NHÂN', '#c2a673', '#5a3a1c'), ('w', 'ĐỘI BÓNG NHÍ', '#eef2f2', '#c84a5a'), ('w', 'ĐỘI BÓNG NHÍ', '#e6f0ee', '#d8607a')] + [('b', 'THẦN KIẾM', i) for i in range(1, 9)] + [('w', 'BÉ TẬP VẼ', '#dfeaf4', '#2f5a9a'), ('w', 'CỔ TÍCH VIỆT NAM', '#f4f0e2', '#3a7a4a'), ('w', 'NHỮNG TẤM LÒNG', '#e8e2ce', '#8a4a3a'), ('w', 'MẸO VẶT', '#f0e6da', '#3a3a44')] + [('r', 'THÁM TỬ NHÍ', i) for i in range(4, 8)] + [('p', 'VUI CƯỜI TUỔI THƠ', i) for i in range(11, 18)]
    ims = []; BOOKS.clear()
    for b in L:
        k = b[0]; t = {'w': g.uniform(.0095, .015), 's': .0112, 'p': .0118, 'b': .0128, 'r': .0126}[k]; w = max(12, int(round(t * 2000))); h = {'w': g.uniform(.86, .985), 's': .95, 'p': .965, 'b': .99, 'r': .975}[k]
        if k == 'w': im = spine(w, H, b[2], b[1], b[3], ((.0, .07, b[3]),) if g.random() < .5 else ())
        elif k == 's':
            im = spine(w, H, '#c8322a', b[1], '#f6e04a', ((0, .22, '#2f8a3e'), (.22, .27, '#f0d23a'), (.74, .80, '#f0d23a'), (.80, 1, '#e8b82a')), num=str(b[2]), foot='#1f5a2a'); d = ImageDraw.Draw(im); [d.ellipse((w * .5 - 5, q, w * .5 + 5, q + 10), fill=hx('#f0d23a')) for q in range(8, 70, 15)]
        elif k == 'p': c = ('#f4c63a', '#ee7a9a', '#5ab0dc', '#8cc84a')[b[2] % 4]; im = spine(w, H, '#f7f4ec', b[1], ('#2f6ab8', '#d8465a', '#2f8a5a', '#c8762a')[b[2] % 4], ((0, .10, c), (.90, 1, c)), num=str(b[2]), foot='#ffffff')
        elif k == 'b':
            im = spine(w, H, '#17181c', b[1], '#c9ced6', num=str(b[2]), foot='#e8e8ea', pad=.30); d = ImageDraw.Draw(im); [d.polygon([(w * .5, q - 11), (w * .82, q), (w * .5, q + 11), (w * .18, q)], fill=hx('#b8c6d4')) for q in (30, 60, 90, 262, 292)]; [d.line((2, q, w - 3, q + 5), fill=hx('#5a6470')) for q in range(14, H - 30, 23)]
        else: im = spine(w, H, '#c22a2c', b[1], '#f8f2e4', ((0, .13, '#f0c23a'), (.86, .93, '#1f1f24')), num=str(b[2]), foot='#ffffff')
        a = arr(im) * (.90 + .13 * noise(H, w, 60, 2, int(g.integers(9999))))[..., None]; ims.append(a); BOOKS.append((w / 2000, .176 * h))
    return np.concatenate(ims, 1)
LIES = []
def lying(name, L, wide, seed):
    """a pile of lying books: their backs one over the other; how thick each is goes into LIES"""
    def f():
        g = np.random.default_rng(seed); W = int(wide * 2000); rows = []; th = []
        for words, base, fc, tail, font in L:
            t = g.uniform(.0095, .0152); h = int(round(t * 2000)); im = Image.new('RGB', (W, h), hx(base)); d = ImageDraw.Draw(im); a = 0
            if tail: d.rectangle((0, 0, W * .22, h), fill=hx(tail)); d.rectangle((W * .86, 0, W, h), fill=hx(tail)); d.ellipse((W * .90, h * .2, W * .90 + h * .6, h * .8), fill=hx('#f2efe6')); text_in(d, (6, h * .24, W * .21, h * .78), 'DANH NHÂN THẾ GIỚI', 'cond', hx('#f4f0e6')); a = .24
            text_in(d, (W * (a + .03), h * .14, W * (.84 if tail else .74), h * .88), words, font, hx(fc)); d.rectangle((W * .80, h * .3, W * .815, h * .7), fill=hx(fc)) if not tail else None; d.line((0, 0, W, 0), fill=tuple(min(255, int(v * 1.15)) for v in hx(base))); d.line((0, h - 1, W, h - 1), fill=(24, 20, 18)); rows.append(arr(im) * (.92 + .1 * noise(h, W, 2, 40, int(g.integers(9999))))[..., None]); th.append(h / 2000)
        LIES.append((name, th)); return np.concatenate(rows[::-1] if False else rows)
    SHEET[name] = f
lying('pileA', [('NGHÌN LẺ MỘT ĐÊM', '#2f4f9c', '#f0c84a', None, 'cond'), ('CỔ TÍCH THẾ GIỚI', '#8a3a7a', '#f6ecd8', None, 'cond'), ('NHỮNG THIÊN TÀI CHIẾN THẮNG KHÓ KHĂN', '#3a7ac0', '#f4f2ea', None, 'cond'), ('NÔBEN', '#7a62a8', '#1f1f44', '#c25a6a', 'slab'), ('NIUTƠN', '#8fa8d8', '#1f2f6a', '#5a4a9a', 'slab'), ('NAPÔLÊÔNG', '#6fb0d0', '#16305a', '#2f6a9a', 'slab'), ('MƯỜI VẠN CÂU HỎI VÌ SAO', '#d8a07a', '#5a2a1a', None, 'cond'), ('NHỮNG NGƯỜI KHỐN KHỔ', '#2f6a4a', '#f4f0e0', None, 'cond'), ('THẦN THOẠI BẮC ÂU', '#e6e4ee', '#5a3a8a', None, 'cond'), ('THẦN THOẠI HY LẠP', '#2f68b8', '#f4e8b0', None, 'cond'), ('TRUYỆN KỂ CHO BÉ', '#3a86cc', '#f8f4e8', None, 'cond')], .2, 60)
lying('pileB', [('THƠ TÌNH', '#3a2a2a', '#e8c84a', None, 'cond'), ('HÊLEN', '#e0894a', '#1f2a5a', '#b8443a', 'slab'), ('ANHXTANH', '#c8c04a', '#2a2a5a', '#7a8a3a', 'slab'), ('KHOA HỌC VUI', '#c83a2e', '#f8f0e0', None, 'cond'), ('ĐẤT NƯỚC MÌNH', '#2f4a9c', '#f0ead8', None, 'cond'), ('SỔ TAY NỘI TRỢ', '#e8e6e0', '#3a3a44', None, 'cond'), ('NHÀ TOÁN HỌC', '#f0e8d4', '#c03030', None, 'cond'), ('10 NHÀ ÂM NHẠC LỚN THẾ GIỚI', '#e6cf9a', '#6a3a2a', None, 'cond'), ('ĐẠO LÀM NGƯỜI', '#e8b94a', '#3a2a5a', None, 'cond'), ('LỊCH SỬ ÂM NHẠC', '#e2c678', '#7a4a1a', None, 'cond')], .187, 61)
@on('old')
def old_():
    g = np.random.default_rng(8); r = []
    for i in range(8): w = int(g.uniform(24, 36)); c = np.zeros((256, w, 3), np.float32); c[:] = hexc(('#b8a88a', '#cfc4a6', '#8f8468', '#c8bea0')[i % 4]); c *= (.72 + .4 * noise(256, w, 3, w // 2, i, False))[..., None]; c[:, 0] *= .4; c[:, -1] *= .6; r.append(c)
    return np.concatenate(r, 1)
@on('discs')
def discs_():
    g = np.random.default_rng(9); r = []
    for i in range(16): c = np.zeros((20, 290, 3), np.float32); c[:] = hexc(('#23262c', '#2a2c33', '#1f3f4a', '#2f7fa8', '#3a5a38', '#22252a', '#b8b23a', '#2a6a7a')[int(g.integers(8))]); im = pil(c); d = ImageDraw.Draw(im); g.random() < .6 and text_in(d, (g.uniform(8, 60), 4, 270, 15), ('NHẠC TRỮ TÌNH', 'GUITAR CỔ ĐIỂN', 'PHIM TRUYỆN', 'CA NHẠC THIẾU NHI')[int(g.integers(4))], 'cond', hx('#d8dcde')); c = arr(im); c[0] = 150; c[1] = 90; c[-2:] = 14; c[:, :3] *= .5; r.append(c)
    return np.concatenate(r)
def brushed(w, h, c, seed=1, k=.05): return np.full((h, w, 3), hexc(c), np.float32) * (1 - k + 2 * k * noise(h, w, h, 3, seed, False))[..., None]
@on('stereo')
def stereo_():
    a = pil(brushed(840, 150, '#b9b6a8', 11)); d = ImageDraw.Draw(a); d.rounded_rectangle((300, 26, 600, 84), 5, fill=hx('#141518')); d.rectangle((306, 32, 594, 54), fill=hx('#23262b')); d.text((450, 43), 'STEREO CASSETTE', font=F('cond', 17), fill=hx('#9aa0a6'), anchor='mm'); d.rectangle((0, 100, 840, 103), fill=hx('#8d8a7e')); d.rectangle((0, 0, 839, 149), outline=hx('#7b786c'), width=2)
    for x in (52, 98): [d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=hx('#3a3a3c'), outline=hx('#e4e2d8'), width=3) for y in (76, 118)]
    [d.rounded_rectangle((x, 116, x + 46, 130), 3, fill=hx('#d9d6ca'), outline=hx('#77746a')) for x in range(300, 600, 56)]; [d.text((x, y), t, font=F('cond', 13), fill=hx('#3f3e3a')) for x, y, t in ((36, 20, 'POWER'), (160, 40, 'TONE'), (160, 78, 'BALANCE'), (640, 26, 'PLAY'), (640, 60, 'STOP'), (640, 94, 'REC'))]; [d.rounded_rectangle((x, y, x + 52, y + 14), 3, fill=hx('#dcd9cd'), outline=hx('#77746a')) for x in (700, 764) for y in (26, 60)]; d.rectangle((612, 104, 632, 128), fill=hx('#7a2f22')); return arr(a)
@on('dvd')
def dvd_():
    a = pil(brushed(740, 84, '#cfd1cd', 12)); d = ImageDraw.Draw(a); d.rectangle((0, 0, 740, 20), fill=hx('#17181b')); d.rounded_rectangle((60, 34, 380, 58), 4, fill=hx('#24262a')); d.text((22, 46), 'DVD', font=F('cond', 18), fill=hx('#3a3a40'), anchor='mm'); [d.rounded_rectangle((x, 38, x + 26, 54), 3, fill=hx('#eceeea'), outline=hx('#85878a')) for x in (430, 470, 510, 550)]; d.rectangle((620, 38, 700, 56), fill=hx('#1c1d20')); d.line((0, 72, 740, 72), fill=hx('#8c8e8c'), width=2); return arr(a)
@on('tuner')
def tuner_():
    a = Image.new('RGB', (720, 124), hx('#141518')); d = ImageDraw.Draw(a); d.rounded_rectangle((330, 30, 712, 96), 30, fill=hx('#090a0b'), outline=hx('#2f3136'), width=3); d.text((30, 20), 'ĐẦU THU SỐ', font=F('cond', 20), fill=hx('#a9adb3'), anchor='lm')
    for x, y in ((52, 72), (262, 72), (128, 74), (190, 74), (159, 52), (159, 96), (159, 74)): d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=hx('#6d7178')); d.ellipse((x - 11, y - 12, x + 9, y + 8), fill=hx('#dfe2e4'))
    [d.text((x, 110), t, font=F('cond', 14), fill=hx('#9a9ea4'), anchor='mm') for x, t in ((52, 'NGUỒN'), (262, 'MENU'))]; d.text((690, 112), 'SỐ', font=F('serifi', 16), fill=hx('#9a9ea4'), anchor='mm'); return arr(a)
@on('hifi')
def hifi_():
    """the loudspeaker's silver front, 0.19 × 0.30 m: what is written round its knobs"""
    a = pil(np.full((600, 380, 3), hexc('#bfc1c2'), np.float32) * (.96 + .08 * noise(600, 380, 300, 190, 13, False))[..., None]); d = ImageDraw.Draw(a); d.rectangle((0, 254, 380, 260), fill=hx('#75777a')); d.rectangle((0, 261, 380, 264), fill=hx('#e6e7e8')); d.text((12, 34), 'Hi-Fi', font=F('lob', 34), fill=hx('#33343a'), anchor='lm'); d.text((40, 62), 'LOA SIÊU TRẦM', font=F('cond', 14), fill=hx('#33343a'), anchor='lm') if False else None
    for y, t in ((46, 'VOLUME'), (102, 'BASS'), (158, 'TREBLE'), (214, 'BALANCE')): d.text((330, y + 24), t, font=F('cond', 14), fill=hx('#3a3b40'), anchor='mm'); [d.ellipse((330 + 23 * np.cos(q) - 1.6, y + 23 * np.sin(q) - 1.6, 330 + 23 * np.cos(q) + 1.6, y + 23 * np.sin(q) + 1.6), fill=hx('#3a3b40')) for q in np.radians(np.linspace(140, 400, 9))]
    return arr(a)
@on('tvfoot')
def tvfoot_():
    a = Image.new('RGB', (880, 110), hx('#3e4146')); d = ImageDraw.Draw(a); d.rounded_rectangle((330, 38, 640, 98), 8, fill=hx('#35383c'), outline=hx('#26282b'), width=3); [d.rounded_rectangle((345 + i * 58, 56, 390 + i * 58, 74), 4, fill=hx('#4d5156'), outline=hx('#222427')) for i in range(5)]; d.rounded_rectangle((670, 40, 740, 96), 6, fill=hx('#303338'), outline=hx('#222427'), width=2); d.text((705, 56), 'AV', font=F('cond', 15), fill=hx('#a9adb0'), anchor='mm'); d.ellipse((778, 42, 830, 94), fill=hx('#4a4e53'), outline=hx('#1f2124'), width=4); d.text((804, 28), 'POWER', font=F('cond', 17), fill=hx('#6fb88a'), anchor='mm'); d.ellipse((752, 66, 760, 74), fill=hx('#7a2a22')); return arr(a)
@on('crtfoot')
def crtfoot_():
    a = Image.new('RGB', (720, 100), hx('#d9d3bd')); d = ImageDraw.Draw(a); [d.rounded_rectangle((60 + i * 34, 40, 82 + i * 34, 62), 9, fill=hx('#e6e1ce'), outline=hx('#a29c86'), width=2) for i in range(3)]; d.ellipse((176, 34, 232, 68), fill=hx('#e6e1ce'), outline=hx('#a29c86'), width=2); [d.rounded_rectangle((250 + i * 34, 40, 272 + i * 34, 62), 9, fill=hx('#e6e1ce'), outline=hx('#a29c86'), width=2) for i in range(3)]; d.text((500, 34), 'MÀN HÌNH 17"', font=F('cond', 19), fill=hx('#6a6656'), anchor='mm'); d.rounded_rectangle((610, 30, 656, 76), 4, fill=hx('#efebdc'), outline=hx('#9a947e'), width=2); d.ellipse((588, 48, 596, 56), fill=hx('#5a8a4a')); return arr(a)
@on('keys')
def keys_():
    """a keyboard's panel, 0.94 × 0.15 m: loudspeakers' slots at both ends, lists of sounds, a screen, small knobs in rows (017)"""
    W, H = 1500, 240; a = pil(np.full((H, W, 3), hexc('#1d1f22'), np.float32) * (.92 + .16 * noise(H, W, 120, 700, 14, False))[..., None]); d = ImageDraw.Draw(a)
    for x0 in (24, W - 254): [d.rounded_rectangle((x0, 26 + i * 15, x0 + 230, 33 + i * 15), 3, fill=hx('#0b0c0d')) for i in range(13)]
    g = np.random.default_rng(15)
    for c in range(9): X = 286 + c * 34; [d.line((X, y, X + int(g.uniform(14, 29)), y), fill=hx('#8a4038' if r % 9 == 0 else '#777b80'), width=2) for r, y in enumerate(range(22, 118, 5))]
    d.rounded_rectangle((606, 20, 906, 104), 6, fill=hx('#0e0f10')); d.rectangle((618, 30, 894, 92), fill=hx('#c98a2e')); d.text((632, 46), '001  ĐÀN PIANO', font=F('cond', 26), fill=hx('#3a2408'), anchor='lm'); [d.rectangle((632 + i * 8, 66, 637 + i * 8, 84 if i % 7 not in (1, 3, 5) else 76), fill=hx('#6a4412')) for i in range(31)]
    d.rounded_rectangle((286, 132, 330, 220), 5, fill=hx('#0c0d0e')); d.rounded_rectangle((292, 160, 324, 182), 4, fill=hx('#565a60')); d.text((308, 228), 'VOLUME', font=F('cond', 14), fill=hx('#9a9ea2'), anchor='mm')
    for r in range(3): [d.rounded_rectangle((352 + i * 44, 134 + r * 30, 388 + i * 44, 150 + r * 30), 5, fill=hx('#43474c' if (i + r) % 6 else '#7a2a24'), outline=hx('#0c0d0e')) for i in range(12)]
    [d.text((352 + i * 44, 126), t, font=F('cond', 13), fill=hx('#a04a40')) for i, t in ((0, 'STYLE'), (3, 'TEMPO'), (6, 'SONG'), (9, 'TONE'))]
    for r in range(4): [d.rounded_rectangle((950 + i * 40, 26 + r * 34, 982 + i * 40, 46 + r * 34), 5, fill=hx('#50545a'), outline=hx('#0c0d0e')) for i in range(3)]
    d.ellipse((1100, 36, 1200, 136), fill=hx('#2c2f33'), outline=hx('#0c0d0e'), width=4); [d.ellipse((1150 + 30 * np.cos(q) - 10, 86 + 30 * np.sin(q) - 10, 1150 + 30 * np.cos(q) + 10, 86 + 30 * np.sin(q) + 10), fill=hx('#4a4e54')) for q in np.radians((0, 90, 180, 270))]; [d.rounded_rectangle((930 + i * 40, 176, 964 + i * 40, 192), 5, fill=hx('#50545a')) for i in range(7)]; d.line((0, 236, W, 236), fill=hx('#5a5e63'), width=2); return arr(a)
@on('tin')
def tin_():
    """round the red biscuit tin, 0.40 m of its side twice over (044)"""
    W, H = 640, 84; a = Image.new('RGB', (W, H), hx('#b0161c')); d = ImageDraw.Draw(a); d.rectangle((0, 0, W, 9), fill=hx('#d8b05a')); d.text((30, 46), 'Bánh quy bơ', font=F('lob', 46), fill=hx('#f0d48a'), anchor='lm')
    for i, x in enumerate((330, 392, 454)): (d.rounded_rectangle((x - 24, 22, x + 24, 70), 6, fill=hx('#dcae6a')) if i == 1 else d.ellipse((x - 25, 21, x + 25, 71), fill=hx('#dcae6a'))); [d.ellipse((x + a_ - 2.5, 46 + b_ - 2.5, x + a_ + 2.5, 46 + b_ + 2.5), fill=hx('#a87438')) for a_ in (-11, 0, 11) for b_ in (-11, 0, 11)]
    d.rectangle((500, 12, 640, 84), fill=hx('#d8b98a')); [d.ellipse((506 + i * 26, 18 + (i % 2) * 24, 546 + i * 26, 58 + (i % 2) * 24), fill=hx(q)) for i, q in enumerate(('#c89048', '#dcb070', '#b87c3a', '#d8a45a'))]; return arr(a)
@on('tinlid')
def tinlid_():
    S = 330; k = 3; g = np.random.default_rng(16)
    def f(d, k, im):
        d.ellipse((0, 0, S * k, S * k), fill=hx('#a8141a')); d.ellipse((22 * k, 22 * k, (S - 22) * k, (S - 22) * k), fill=hx('#d9bf8a'))
        for _ in range(26):
            t, r = g.uniform(0, 6.28), 118 * np.sqrt(g.random()); X, Y = (S / 2 + r * np.cos(t)) * k, (S / 2 + r * np.sin(t)) * k; q = g.uniform(20, 28) * k; c = ('#c8924a', '#deb676', '#b57a38', '#e4c48c')[g.integers(4)]; d.ellipse((X - q, Y - q, X + q, Y + q), fill=hx(c), outline=hx('#8a5a28'), width=k); [d.arc((X - q * s, Y - q * s, X + q * s, Y + q * s), 0, 360, fill=hx('#a9713a'), width=k) for s in (.68, .38)]
        d.ellipse((205 * k, 96 * k, 290 * k, 150 * k), fill=hx('#f2efe8'), outline=hx('#b8b2a4'), width=2 * k); d.ellipse((216 * k, 103 * k, 279 * k, 141 * k), fill=hx('#4a2a1a')); [d.arc((q * k, q * k, (S - q) * k, (S - q) * k), 0, 360, fill=hx('#e2c47a'), width=2 * k) for q in (8, 22)]
    return arr(big(S, S, k, f, '#a8141a'))
def fish(d, x, y, r, c, flip=1, stripe=None):
    p = lambda a, b: (x + a * r * flip, y + b * r); d.polygon([p(.75, 0), p(1.5, -.55), p(1.32, 0), p(1.5, .55)], fill=hx(c)); d.polygon([p(-.1, -.5), p(.5, -.9), p(.62, -.3)], fill=hx(c)); e = [p(np.cos(t) * 1.0, np.sin(t) * .62) for t in np.linspace(0, 6.283, 40)]; d.polygon(e, fill=hx(c)); stripe and [d.line([p(s, -.52), p(s + .06, 0), p(s, .52)], fill=hx(stripe), width=max(2, int(r * .13))) for s in (-.12, .28)]; a = p(-.55, -.14); d.ellipse((a[0] - r * .17, a[1] - r * .17, a[0] + r * .17, a[1] + r * .17), fill=(250, 250, 248)); d.ellipse((a[0] - r * .09, a[1] - r * .09, a[0] + r * .09, a[1] + r * .09), fill=(12, 12, 14)); d.line([p(-.99, .16), p(-.90, .24), p(-.76, .22)], fill=(60, 26, 20), width=max(2, int(r * .05)), joint='curve')
def sea(w, h, seed):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); c = ramp(np.clip(.15 + .8 * (1 - y / h) + .25 * (fbm(h, w, 3, 4, seed, 3) - .5), 0, 1), '#101f5a', '#1c3f9c', '#2f6fd0', '#58a8ea'); im = pil(c); d = ImageDraw.Draw(im); g = np.random.default_rng(seed); [d.ellipse((a - r, b - r, a + r, b + r), outline=hx('#a8d8f6'), width=2) for a, b, r in zip(g.uniform(0, w, w // 22), g.uniform(0, h, w // 22), g.uniform(3, 11, w // 22))]; return im, d
def emblem(d, x, y, r):
    d.ellipse((x - r * 1.25, y - r, x + r * 1.25, y + r), fill=hx('#f4f4f0')); d.ellipse((x - r * 1.12, y - r * .88, x + r * 1.12, y + r * .88), fill=hx('#c8281e')); d.ellipse((x - r * .82, y - r * .62, x + r * .82, y + r * .62), fill=hx('#3f9ad8')); [d.ellipse((x + r * a - r * .13, y + r * b - r * .10, x + r * a + r * .13, y + r * b + r * .10), fill=hx(c)) for a, b, c in ((-.45, -.2, '#e8c83a'), (.1, -.35, '#d8322c'), (.5, 0, '#f08a2a'), (-.2, .25, '#3aa84a'), (.3, .3, '#e86aa0'))]
@on('toytop')
def toytop_():
    """the lid of the fishing game, 0.38 × 0.30 m, a round window in it (025, 026); words of our own"""
    im, d = sea(760, 600, 17); d.polygon([(0, 0), (760, 0), (760, 62), (0, 104)], fill=hx('#17181c')); text_in(d, (30, 6, 560, 74), 'BỘ CÂU CÁ', 'slab', hx('#e8502a')); fish(d, 660, 210, 74, '#f0902a', 1, '#fbe8c0'); fish(d, 110, 430, 60, '#e8c23a', -1); emblem(d, 650, 390, 56); t = Image.new('RGBA', (620, 110), (0, 0, 0, 0)); text_in(ImageDraw.Draw(t), (6, 6, 614, 104), 'CÂU CÁ VUI', 'slab', (*hx('#7fd4f6'), 255), stroke=5, sfill=(*hx('#12265a'), 255)); im.paste(t, (70, 480), t); d.rectangle((0, 582, 760, 600), fill=hx('#17181c')); return arr(im)
@on('toylong')
def toylong_():
    im, d = sea(760, 240, 18); emblem(d, 120, 100, 70); d.line((60, 222, 210, 176), fill=hx('#e23a24'), width=8)
    for i, x in enumerate((268, 430, 592)): d.rectangle((x, 60, x + 136, 168), fill=hx('#1b1d22'), outline=hx('#8fd0f0'), width=4); [d.ellipse((x + 20 + q * 26, 84 + (q * 37 + i * 20) % 50, x + 52 + q * 26, 108 + (q * 37 + i * 20) % 50), fill=hx(c)) for q, c in enumerate(('#e8c23a', '#d8322c', '#3aa84a', '#f08a2a'))]
    text_in(d, (280, 180, 720, 228), 'Bật công tắc rồi thả cần', 'cond', hx('#e8f2fa')); text_in(d, (270, 10, 500, 50), 'CÂU CÁ', 'slab', hx('#f6d23a')); return arr(im)
@on('toyshort')
def toyshort_():
    im, d = sea(600, 240, 19); d.rectangle((0, 0, 600, 34), fill=hx('#17181c')); text_in(d, (20, 4, 260, 30), 'DÙNG PIN', 'cond', hx('#e8e23a')); fish(d, 130, 140, 82, '#f28a24', 1, '#fbe8c0'); t = Image.new('RGBA', (330, 150), (0, 0, 0, 0)); q = ImageDraw.Draw(t); text_in(q, (4, 2, 326, 74), 'CÂU', 'slab', (*hx('#f4d23a'), 255), stroke=4, sfill=(*hx('#7a1f6a'), 255)); text_in(q, (4, 76, 326, 148), 'CÁ', 'slab', (*hx('#f0709a'), 255), stroke=4, sfill=(*hx('#7a1f6a'), 255)); t = t.rotate(8, expand=False); im.paste(t, (262, 62), t); return arr(im)
@on('clock')
def clock_():
    S = 200
    def f(d, k, im):
        d.ellipse((0, 0, S * k, S * k), fill=hx('#dfe6d0')); d.ellipse((50 * k, 50 * k, 150 * k, 150 * k), fill=hx('#e2d088'))
        for i in range(12): t = np.radians(i * 30); a, b = np.sin(t), -np.cos(t); d.line([((100 + a * 72) * k, (100 + b * 72) * k), ((100 + a * 90) * k, (100 + b * 90) * k)], fill=hx('#2a3a2c'), width=(7 if i % 3 == 0 else 4) * k)
        for i in range(60): t = np.radians(i * 6); a, b = np.sin(t), -np.cos(t); d.line([((100 + a * 93) * k, (100 + b * 93) * k), ((100 + a * 97) * k, (100 + b * 97) * k)], fill=hx('#2a3a2c'), width=k)
        for h, L, w in ((8.27, 46, 6), (3.2, 70, 4)): t = np.radians(h * 30); d.line([(100 * k, 100 * k), ((100 + np.sin(t) * L) * k, (100 - np.cos(t) * L) * k)], fill=hx('#17181a'), width=w * k)
        d.line([(100 * k, 100 * k), (78 * k, 28 * k)], fill=hx('#c89a3a'), width=2 * k); d.ellipse((94 * k, 94 * k, 106 * k, 106 * k), fill=hx('#c89a3a'))
    return arr(big(S, S, 3, f, '#dfe6d0'))
@on('plate')
def plate_():
    """the keepsake on top: a flag, rings of blue"""
    S = 260
    def f(d, k, im):
        d.ellipse((0, 0, S * k, S * k), fill=hx('#eef0ee')); [d.arc((q * k, q * k, (S - q) * k, (S - q) * k), 0, 360, fill=hx('#7f9ac0'), width=w * k) for q, w in ((4, 2), (54, 1))]; [d.arc((28 * k, 28 * k, (S - 28) * k, (S - 28) * k), a, a + 5, fill=hx('#6f8ab4'), width=7 * k) for a in np.arange(200, 340, 8)]; d.ellipse((92 * k, 120 * k, 168 * k, 196 * k), fill=hx('#b8c8b0'), outline=hx('#5a7a6a'), width=3 * k); p = [(82, 84), (112, 72), (142, 82), (178, 70), (178, 122), (142, 134), (112, 124), (82, 136)]; d.polygon([(a * k, b * k) for a, b in p], fill=hx('#cc2a22')); d.polygon([((130 + r * np.cos(np.radians(-90 + i * 36))) * k, (102 + r * np.sin(np.radians(-90 + i * 36))) * k) for i in range(10) for r in ((16,) if i % 2 == 0 else (7,))], fill=hx('#f2cc3a'))
    return arr(big(S, S, 3, f, '#eef0ee'))
@on('gift')
def gift_():
    a = pil(np.full((420, 160, 3), hexc('#12251c'), np.float32) * (.9 + .2 * noise(420, 160, 6, 90, 20))[..., None]); d = ImageDraw.Draw(a); d.rectangle((5, 5, 154, 414), outline=hx('#b89a4a'), width=3); d.polygon([(5, 190), (154, 128), (154, 196), (5, 258)], fill=hx('#1c1f1c'), outline=hx('#c8a84e')); d.ellipse((62, 48, 98, 84), outline=hx('#c8a84e'), width=4); t = Image.new('RGBA', (150, 40), (0, 0, 0, 0)); text_in(ImageDraw.Draw(t), (6, 4, 144, 36), 'QUÀ BIẾU', 'cond', (*hx('#d8ba62'), 255)); t = t.rotate(22, expand=True, resample=Image.BICUBIC); a.paste(t, (6, 148), t); return arr(a)
@on('saline')
def saline_():
    a = Image.new('RGB', (420, 150), hx('#e9ece4')); d = ImageDraw.Draw(a); d.rectangle((0, 0, 420, 18), fill=hx('#2f6a6a')); d.rectangle((120, 34, 300, 130), fill=hx('#7ab83a')); text_in(d, (130, 40, 290, 84), 'NƯỚC MUỐI', 'cond', hx('#1f3a5a')); text_in(d, (150, 92, 270, 122), 'SINH LÝ', 'cond', hx('#f4f6ec')); [d.line((12, y, 104, y), fill=hx('#8a9494'), width=2) for y in range(40, 140, 11)]; [d.line((314, y, 408, y), fill=hx('#8a9494'), width=2) for y in range(40, 140, 11)]; return arr(a)
@on('redbox')
def redbox_():
    a = Image.new('RGB', (420, 130), hx('#b8161a')); d = ImageDraw.Draw(a); d.rounded_rectangle((180, 18, 240, 62), 6, outline=hx('#f0e2c0'), width=4); d.line((190, 40, 230, 40), fill=hx('#f0e2c0'), width=4); text_in(d, (110, 72, 310, 112), 'BÁNH NƯỚNG', 'cond', hx('#f2e6cc')); return arr(a)
@on('lids')
def lids_():
    """the foil over three jelly cups"""
    g = np.random.default_rng(21); r = []
    for j in range(3):
        c = pil(ramp(np.clip(noise(96, 96, 9, 9, 22 + j), 0, 1), '#c9ccd0', '#eef0ee', '#dfe2e6')); d = ImageDraw.Draw(c); [d.ellipse((a - q, b - q, a + q, b + q), fill=hx(('#c8285a', '#3f9a3a', '#7a3a8a', '#e8b83a', '#2f6ab0')[g.integers(5)])) for a, b, q in zip(g.uniform(8, 88, 15), g.uniform(8, 88, 15), g.uniform(4, 11, 15))]; text_in(d, (14, 36, 82, 62), 'THẠCH', 'slab', hx('#ffffff'), stroke=3, sfill=hx('#7a2a6a')); r.append(arr(c))
    return np.concatenate(r, 1)
@on('dish')
def dish_():
    S = 300
    def f(d, k, im): d.ellipse((0, 0, S * k, S * k), fill=hx('#eeefec')); [d.arc((q * k, q * k, (S - q) * k, (S - q) * k), 0, 360, fill=hx('#c8a89a'), width=k) for q in (6, 10)]; [d.line([(150 * k, 238 * k), ((150 + 60 * np.cos(t)) * k, (238 + 42 * np.sin(t)) * k)], fill=hx('#b8583a'), width=5 * k) for t in np.radians((-160, -135, -110, -80, -50, -25))]
    return arr(big(S, S, 3, f, '#eeefec'))
def blob(im, x, y, r, c, lite, dark, sq=1.):
    """a round fruit: lit from the upper left, darker below"""
    h, w = im.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot(X - x, (Y - y) / sq) / r; m = np.clip((1 - d) * r * .5, 0, 1)[..., None]; l = np.clip(1 - np.hypot(X - x + r * .35, (Y - y) / sq + r * .38) / (r * .75), 0, 1)[..., None] ** 1.6; s = np.clip(d, 0, 1)[..., None] ** 3; col = hexc(c) * (1 - s * .55) + hexc(dark) * s * .55; col = col * (1 - l * .75) + hexc(lite) * l * .75; im[:] = im * (1 - m) + col * m
@on('fruit')
def _fruit():
    """stuck on the refrigerator: tomatoes, halves of orange, greens, a red cabbage, carrots, painted (002, 003)"""
    h, w = 560, 320; g = np.random.default_rng(8); im = np.zeros((h, w, 3), np.float32); im[:] = hexc('#e9efdf'); Y, X = np.mgrid[0:h, 0:w].astype(np.float32); im = im * (1 - .10 * fbm(h, w, 4, 3, 5, 3)[..., None])
    for x, y, r in ((40, 300, 34), (92, 282, 30), (150, 296, 36), (210, 280, 30), (262, 300, 36), (60, 350, 40), (128, 344, 34), (300, 340, 34)): blob(im, x, y, r, '#5a9a34', '#c4dc7a', '#2a5a1c'); [cv2.line(im, (int(x), int(y)), (int(x + r * .9 * np.cos(a)), int(y + r * .9 * np.sin(a))), hexc('#a8cc6a').tolist(), 1, cv2.LINE_AA) for a in np.arange(9) * .7]
    for x, y, r, c, l, d in ((60, 60, 62, '#c8301e', '#f49a78', '#7a140c'), (158, 52, 66, '#d23a1e', '#f8a884', '#86180c'), (252, 72, 58, '#c82c1c', '#f0927a', '#74120c'), (112, 122, 60, '#d8441e', '#fab48a', '#8a1e0c'), (206, 138, 58, '#d03420', '#f6a080', '#821810')): blob(im, x, y, r, c, l, d, .92); cv2.circle(im, (int(x + r * .1), int(y - r * .42)), 6, hexc('#4a7a2a').tolist(), -1, cv2.LINE_AA)
    for x, y, r in ((46, 206, 50), (138, 222, 44), (268, 212, 48)):
        cv2.circle(im, (x, y), r, hexc('#e8861a').tolist(), -1, cv2.LINE_AA); cv2.circle(im, (x, y), int(r * .88), hexc('#f8dca0').tolist(), -1, cv2.LINE_AA); cv2.circle(im, (x, y), int(r * .80), hexc('#f2a02e').tolist(), -1, cv2.LINE_AA); [cv2.line(im, (x, y), (int(x + r * .8 * np.cos(a)), int(y + r * .8 * np.sin(a))), hexc('#fbe2ae').tolist(), 2, cv2.LINE_AA) for a in np.arange(10) * .6283]
    blob(im, 226, 404, 52, '#7a3a78', '#d8a8d0', '#3a1440'); [cv2.ellipse(im, (226, 404), (int(50 * q), int(44 * q)), 0, 20, 330, hexc('#e0c0dc').tolist(), 2, cv2.LINE_AA) for q in (.35, .6, .85)]
    for i in range(46): a, q = g.uniform(0, 6.28), g.uniform(0, 44); blob(im, 118 + q * np.cos(a), 410 + q * .8 * np.sin(a), g.uniform(9, 14), '#3a7a2c', '#8ab85a', '#1c4a18')
    for i in range(9): x = 18 + i * 36; cv2.fillConvexPoly(im, np.array([[x, 470], [x + 26, 462], [x + 58, 556], [x + 46, 559]], np.int32), hexc(('#e0641c', '#ee7a26', '#d2541a')[i % 3]).tolist(), cv2.LINE_AA)
    return im
@on('cool')
def _cool():
    """stuck on the freezer's door: cold blue, bubbles and drops (002, 003)"""
    h, w = 280, 320; g = np.random.default_rng(9); im = ramp(np.clip(.15 + .8 * fbm(h, w, 5, 4, 41, 4) + .2 * np.linspace(0, 1, h)[:, None], 0, 1), '#4a92c8', '#8ec4e4', '#d6ecf6').astype(np.float32)
    for _ in range(60): x, y, r = g.uniform(0, w), g.uniform(0, h), g.uniform(3, 13); cv2.circle(im, (int(x), int(y)), int(r), hexc('#e8f6fb').tolist(), 1, cv2.LINE_AA); cv2.circle(im, (int(x - r * .3), int(y - r * .3)), max(1, int(r * .25)), hexc('#ffffff').tolist(), -1, cv2.LINE_AA)
    return im
@on('gig')
def _gig():
    def dr(d, k, im): t = Image.new('RGBA', im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(t); text_in(q, (10 * k, 6 * k, im.size[0] - 10 * k, im.size[1] - 6 * k), 'GUITAR', 'slab', (*hx('#d6d8da'), 255)); im.paste(t, (0, 0), t)
    return arr(big(420, 92, 3, dr, '#34363c'))
def sheet_():
    """lays them all on one picture and writes down where each came to lie (h3print.json: u0, v0, u1, v1; v from below)"""
    A = {n: np.clip(f(), 0, 255).astype(np.uint8) for n, f in SHEET.items()}; W = 2048; order = sorted(A, key=lambda n: -A[n].shape[0]); x = y = sh = 0; at = {}
    for n in order:
        h, w = A[n].shape[:2]; assert w + 4 <= W, n
        if x + w + 4 > W: x = 0; y += sh; sh = 0
        at[n] = (x + 2, y + 2, w, h); x += w + 4; sh = max(sh, h + 4)
    H = -(-(y + sh) // 64) * 64; im = np.zeros((H, W, 3), np.uint8); im[:] = 40
    for n, (a, b, w, h) in at.items(): im[b - 2:b + h + 2, a - 2:a + w + 2] = cv2.copyMakeBorder(A[n], 2, 2, 2, 2, cv2.BORDER_REPLICATE)
    save('h3print', im.astype(np.float32), 80); json.dump(dict(at={n: [(a + .5) / W, 1 - (b + h - .5) / H, (a + w - .5) / W, 1 - (b + .5) / H] for n, (a, b, w, h) in at.items()}, books=BOOKS, lies=dict(LIES)), open(OUT + '/h3print.json', 'w')); print('h3print', W, H, {n: v[2:] for n, v in at.items()})
# ─────────────────────────────────────────────── bags of sweets
def bags():
    """four faces of bags, 420 × 560 each, on one picture: rings of onion before and behind, potato chips, popped corn; two small gilt packets below (021, 025). Words of our own"""
    w, h = 420, 560; g = np.random.default_rng(23); T = []
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); c = ramp(np.clip(.4 + .5 * np.sin(x / 90 + y / 140) * .6 + .3 * (fbm(h, w, 4, 3, 24, 3) - .5), 0, 1), '#1f8a1c', '#3cb428', '#86d83a'); a = pil(c); d = ImageDraw.Draw(a)
    for _ in range(20): X, Y, r = g.uniform(30, 390), g.uniform(300, 520), g.uniform(26, 44); d.ellipse((X - r, Y - r * .8, X + r, Y + r * .8), outline=hx('#c8963a'), width=15); d.ellipse((X - r + 3, Y - r * .8 + 2, X + r - 3, Y + r * .8 - 4), outline=hx('#efd58a'), width=8)
    t = Image.new('RGBA', (400, 210), (0, 0, 0, 0)); q = ImageDraw.Draw(t); text_in(q, (10, 6, 390, 104), 'VÒNG', 'slab', (*hx('#7ad0f4'), 255), stroke=9, sfill=(*hx('#d8281e'), 255)); text_in(q, (30, 104, 370, 204), 'HÀNH', 'slab', (*hx('#7ad0f4'), 255), stroke=9, sfill=(*hx('#d8281e'), 255)); a.paste(t, (10, 80), t); d.ellipse((286, 36, 340, 70), fill=hx('#d8281e')); T.append(arr(a))
    a = pil(c[::-1]); d = ImageDraw.Draw(a); d.rounded_rectangle((60, 90, 360, 330), 8, fill=hx('#e9efe4')); [d.line((78, yy, 78 + int(g.uniform(150, 262)), yy), fill=hx('#6a8a6a'), width=3) for yy in range(108, 320, 13)]; t = Image.new('RGBA', (330, 130), (0, 0, 0, 0)); q = ImageDraw.Draw(t); text_in(q, (8, 6, 322, 62), 'VÒNG', 'slab', (*hx('#7ad0f4'), 255), stroke=6, sfill=(*hx('#d8281e'), 255)); text_in(q, (8, 64, 322, 124), 'HÀNH', 'slab', (*hx('#7ad0f4'), 255), stroke=6, sfill=(*hx('#d8281e'), 255)); a.paste(t, (45, 370), t); [d.line((290 + i * 7, 516, 290 + i * 7, 546), fill=(20, 24, 20), width=int(g.integers(1, 4))) for i in range(12)]; T.append(arr(a))
    c2 = ramp(np.clip(y / h * 1.15 + .12 * np.sin(x / 70), 0, 1), '#f4c81e', '#f08a1e', '#e2481a', '#d8381a'); a = pil(c2); d = ImageDraw.Draw(a); d.ellipse((-60, 150, 300, 430), fill=hx('#f6f4ee')); [d.ellipse((X - 48, Y - 36, X + 48, Y + 36), fill=hx('#e8b84a'), outline=hx('#c8882a'), width=4) for X, Y in ((70, 380), (150, 430), (240, 400), (110, 480), (300, 470), (210, 500))]; [d.line((X - 30, Y + s, X + 30, Y + s + 6), fill=hx('#d09a34'), width=3) for X, Y in ((70, 380), (150, 430), (240, 400), (110, 480), (300, 470), (210, 500)) for s in (-16, -4, 8)]; [d.ellipse((X - 52, Y - 46, X + 52, Y + 46), fill=hx('#e87a1a'), outline=hx('#c85a12'), width=4) for X, Y in ((90, 250), (180, 230))]; t = Image.new('RGBA', (400, 120), (0, 0, 0, 0)); text_in(ImageDraw.Draw(t), (8, 8, 392, 112), 'Khoai tây', 'lob', (*hx('#24307a'), 255), stroke=6, sfill=(*hx('#f8f2e0'), 255)); t = t.rotate(6, expand=True, resample=Image.BICUBIC); a.paste(t, (6, 40), t); T.append(arr(a))
    c3 = ramp(np.clip(.3 + .6 * fbm(h, w, 3, 3, 25, 3) + .3 * np.sin(x / 120 - y / 100), 0, 1), '#8fc4e6', '#d3e8f4', '#fbfcfb'); a = pil(c3); d = ImageDraw.Draw(a)
    for _ in range(26): X, Y = g.uniform(60, 360), g.uniform(330, 500); [d.ellipse((X + u - 13, Y + v - 12, X + u + 13, Y + v + 12), fill=hx(q_), outline=hx('#e0c890')) for u, v, q_ in ((-10, 0, '#f6ecc8'), (9, -6, '#fbf6e4'), (3, 9, '#f0dca0'))]
    t = Image.new('RGBA', (400, 210), (0, 0, 0, 0)); q = ImageDraw.Draw(t); text_in(q, (10, 6, 390, 104), 'Bắp', 'lob', (*hx('#f0b81e'), 255), stroke=8, sfill=(*hx('#d8602a'), 255)); text_in(q, (30, 104, 370, 204), 'ngọt', 'lob', (*hx('#f0b81e'), 255), stroke=8, sfill=(*hx('#d8602a'), 255)); a.paste(t, (10, 70), t); T.append(arr(a))
    P = []
    for j in range(2):
        W2, H2 = 420, 232; y2, x2 = np.mgrid[0:H2, 0:W2].astype(np.float32); c = ramp(np.clip(.35 + .8 * (fbm(H2, W2, 5, 7, 26 + j, 4) - .3), 0, 1), '#7a6a1c', '#b8a23a', '#e2d482', '#8a9a3a'); a = pil(c); d = ImageDraw.Draw(a); d.polygon([(0, 0), (W2 * .42, 0), (W2 * .30, H2), (0, H2)], fill=hx('#1f5f2e')); t = turned(80, 190, 'BÁNH TRỨNG', 'slab', '#f0e2a0'); a.paste(t, (24, 20), t); d.ellipse((230, 60, 372, 186), fill=hx('#e8a43a')); d.ellipse((250, 74, 352, 160), fill=hx('#f6d684')); P.append(arr(a))
    top = np.concatenate(T[:2], 1); mid = np.concatenate(T[2:], 1); low = np.concatenate(P, 1); im = np.concatenate([top, mid, low]); print('h3bags', im.shape); save('h3bags', im, 80)
def small():
    """two small prints: dark stars on dark red (the bag on the hook by the door: 043, 059); tiny red flowers on white (the cloth on the chair, a blouse on the mattress: 044, 051)"""
    S = 256; im = Image.new('RGB', (S * 4, S * 4), hx('#9c1c28')); d = ImageDraw.Draw(im)
    for x, y, r in ((.22, .24, .15), (.72, .20, .09), (.50, .62, .17), (.90, .72, .11), (.10, .80, .09)):
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): d.polygon([((x + a + r * (1 if i % 2 == 0 else .42) * np.sin(i * np.pi / 5 + x * 9)) * S * 4, (y + b - r * (1 if i % 2 == 0 else .42) * np.cos(i * np.pi / 5 + x * 9)) * S * 4) for i in range(10)], fill=hx('#4a1018'))
    save('h3stars', arr(im.resize((S, S), Image.LANCZOS)) * (.92 + .12 * noise(S, S, 120, 120, 5, False))[..., None], 78)
    im = Image.new('RGB', (S * 4, S * 4), hx('#eceeea')); d = ImageDraw.Draw(im); g = np.random.default_rng(3)
    for x, y in ((.16, .20), (.62, .12), (.86, .46), (.38, .52), (.12, .76), (.66, .80)):
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                X, Y = (x + a) * S * 4, (y + b) * S * 4; d.line([(X, Y), (X + 60, Y + 90)], fill=hx('#5a8a4a'), width=9); [d.ellipse((X + 34 * np.cos(t) - 24, Y + 34 * np.sin(t) - 24, X + 34 * np.cos(t) + 24, Y + 34 * np.sin(t) + 24), fill=hx('#c8283a')) for t in np.arange(5) * 1.2566]; d.ellipse((X - 14, Y - 14, X + 14, Y + 14), fill=hx('#e8c23a')); d.ellipse((X + 46, Y + 62, X + 84, Y + 84), fill=hx('#6a9a52'))
    save('h3sprig', arr(im.resize((S, S), Image.LANCZOS)) * (.94 + .08 * noise(S, S, 120, 120, 6, False))[..., None], 80)
def balloon_():
    """white flowers, leaves and baskets drawn on yellow-green rubber (032)"""
    S = 512; im = Image.new('RGB', (S * 2, S * 2), hx('#aeb337')); d = ImageDraw.Draw(im); g = np.random.default_rng(12); w = hx('#dde2a4'); at = [(a, b) for a in (-2 * S, 0, 2 * S) for b in (-2 * S, 0, 2 * S)]
    for i in range(34):
        X, Y, r, q = g.uniform(0, 2 * S), g.uniform(0, 2 * S), g.uniform(26, 50), g.uniform(0, 6.28)
        for a, b in at:
            x, y = X + a, Y + b
            if not (-90 < x < 2 * S + 90 and -90 < y < 2 * S + 90): continue
            if i % 3 == 0: [d.ellipse((x + r * .62 * np.cos(t) - r * .36, y + r * .62 * np.sin(t) - r * .36, x + r * .62 * np.cos(t) + r * .36, y + r * .62 * np.sin(t) + r * .36), outline=w, width=6) for t in q + np.arange(5) * 1.2566]; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=w)
            elif i % 3 == 1: p = [(x + r * t * np.cos(q) - .5 * r * np.sin(q) * np.sin(3.14 * t) * s_, y + r * t * np.sin(q) + .5 * r * np.cos(q) * np.sin(3.14 * t) * s_) for s_ in (1, -1) for t in (np.linspace(0, 1, 8) if s_ > 0 else np.linspace(1, 0, 8))]; d.polygon(p, outline=w, width=6); d.line([(x, y), (x + r * np.cos(q), y + r * np.sin(q))], fill=w, width=4)
            else: d.polygon([(x - r * .7, y - r * .2), (x + r * .7, y - r * .2), (x + r * .45, y + r * .7), (x - r * .45, y + r * .7)], outline=w, width=6); d.arc((x - r * .6, y - r * .9, x + r * .6, y + r * .5), 180, 360, fill=w, width=6); [d.line([(x - r * .55, y + v * r), (x + r * .55, y + v * r)], fill=w, width=4) for v in (.05, .3, .5)]
    for _ in range(90): X, Y = g.uniform(0, 2 * S, 2); q = g.uniform(3, 8); d.ellipse((X - q, Y - q, X + q, Y + q), fill=w)
    save('h3balloon', arr(im.resize((S, S), Image.LANCZOS)), 80)
def chips():
    """polish worn off along an edge: a hair of bare yellow wood, broken here and there, and a few small ragged flakes (013, 037, 039, 045)"""
    H, W = 64, 2048; Y, X = np.mgrid[0:H, 0:W].astype(np.float32); y = Y / H - .5; g = np.random.default_rng(71); line = np.clip(1.5 - np.abs(y * H + 3 * (noise(H, W, 2, 40, 72, False) - .5)) / (1.1 + 1.2 * noise(H, W, 2, 90, 74)), 0, 1) * np.clip((noise(H, W, 2, 26, 75) - .30) * 5, 0, 1); a = line * .9; rag = noise(H, W, 14, 420, 76)
    for _ in range(26): cx, cy, rx, ry = g.uniform(0, W), g.uniform(-.24, .24), g.uniform(3, 15), g.uniform(.06, .20); a = np.maximum(a, np.clip((1.25 - np.hypot(((X - cx + W / 2) % W - W / 2) / rx, (y - cy) / ry) - .9 * (rag - .5)) * 5, 0, 1))
    c = ramp(np.clip(noise(H, W, 20, 300, 73), 0, 1), '#8a5a2a', '#bd8648', '#d6a866'); save('h3chips', np.dstack([c, a * 255]), 84)
def cake():
    """the glaze seen from above: words written in cream, gloss in the brown, crumbs of light; the sweets on it stand as shapes (stair3.py). The name is left out"""
    S = 768; y, x = np.mgrid[0:S, 0:S].astype(np.float32); c = ramp(np.clip(.4 + .5 * (fbm(S, S, 6, 6, 81, 4) - .5) + .16 * (noise(S, S, 300, 300, 82, False) - .5), 0, 1), '#1d0d08', '#2a130c', '#3a1c12'); im = pil(c); t = Image.new('RGBA', (S * 2, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(t); f = F('hand', 176); s = 'Chúc mừng sinh nhật'; L = d.textlength(s, font=f); d.text((S - L / 2, 90), s, font=f, fill=(*hx('#efe6c6'), 255), stroke_width=6, stroke_fill=(*hx('#e6dcb8'), 255)); b_ = t.getbbox(); t = t.crop((b_[0] - 6, b_[1] - 6, b_[2] + 6, b_[3] + 6)); kw = S * .78 / t.size[0]; t = t.resize((int(t.size[0] * kw), int(t.size[1] * kw * 1.25)), Image.LANCZOS).rotate(-3, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', t.size, (0, 0, 0, 0)); sh.putalpha(t.getchannel('A').point(lambda v: int(v * .6))); X, Y = int(S * .5 - t.size[0] / 2), int(S * .70 - t.size[1] / 2); im.paste(sh, (X + 4, Y + 5), sh); im.paste(t, (X, Y), t); d = ImageDraw.Draw(im)
    for q, r in ((3.9, .30), (5.4, .30)): d.line([(S * (.5 + r * np.cos(q) * .9) + 26 * np.sin(k * .8), S * .80 + k * 5 - 20 + 12 * np.cos(k * .8)) for k in range(9)], fill=hx('#efe6c6'), width=7, joint='curve') if False else None
    save('h3cake', arr(im), 84)
ALL = dict(veneer=veneer, floor=floor, mats=mats_, cloth=cloth_, news=news, pictures=pictures, stain=stain, basket=basket, sheet=sheet_, bags=bags, cake=cake, small=small, balloon=balloon_, chips=chips)
if __name__ == '__main__':
    todo = sys.argv[1:] or list(ALL); [ALL[n]() for n in todo]
    import glob; fs = sorted(glob.glob(OUT + '/h3*.webp')); print(len(fs), 'pictures', round(sum(os.path.getsize(f) for f in fs) / 1e3), 'KB', [(os.path.basename(f)[2:-5], round(os.path.getsize(f) / 1e3)) for f in fs])
