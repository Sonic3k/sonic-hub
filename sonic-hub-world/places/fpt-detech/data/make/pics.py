"""Pictures the school's rooms wear, drawn here. Sizes in metres beside each; the floors' patterns were read off his pictures of 28 April 2009 laid flat
(EVIDENCE.md): boards of 60 × 30 cm in a herringbone set askew, 60 cm squares, 10.4 cm split tiles. Names stand in plain letters, no mark is drawn;
what hangs on the walls is made up here, not copied."""
import base, tex, numpy as np, cv2, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from tex import noise, fbm, warp, mix, normal, tiles, wood
tex.OUT = base.TEX; hexc = tex.hexc; save = tex.save
rgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
FD = '/usr/share/fonts/truetype/'
WEIGHT = dict(medium=500, bold=700, extrabold=800)
def font(name, s):
    """'Montserrat:bold:italic', or a file: where the family comes as one file of all weights, the weight is set in it"""
    import subprocess
    if name.startswith('/'): return ImageFont.truetype(name, s)
    q = name.split(':'); p = font.c.get(name) or font.c.setdefault(name, subprocess.run(['fc-match', '-f', '%{file}', name], capture_output=True, text=True).stdout); f = ImageFont.truetype(p, s)
    try: f.set_variation_by_axes([WEIGHT.get(q[1], 400) if len(q) > 1 else 400])
    except Exception: pass
    return f
font.c = {}
def put(name, im, q=88): im.convert('RGB').save(f'{base.TEX}/{name}.webp', quality=q, method=5)
def puta(name, im, q=88): im.convert('RGBA').save(f'{base.TEX}/{name}.webp', quality=q, method=5)
# ── floors ──
def stoneware(h, w, base_, lite, seed, big=6, fine=.10):
    f = fbm(h, w, big, big, seed, 5, .6); g = noise(h, w, h / 2.4, w / 2.4, seed + 3); return mix(hexc(base_), hexc(lite), np.clip(f * .8 + (g - .5) * fine * 4 + .1, 0, 1))
def herring(S=1024):
    """beige boards one way, brown ones the other, at 45°; one period 0.8485 m, bands running along v"""
    P = .6 * 2 ** .5; y, x = np.mgrid[0:S, 0:S].astype(np.float32); X, Z = (x + .5) / S * P, (y + .5) / S * P; a = .3; i_, j_ = (X + Z) / 2 ** .5 / a, (X - Z) / 2 ** .5 / a          # along e1 (right and down), along e2 (right and up)
    i, j = np.floor(i_).astype(int), np.floor(j_).astype(int); u, v = i_ - i, j_ - j; m = (i + j) % 4; hor = m < 2                                                             # boards along e1: cells m 0, 1
    L = np.where(hor, u + (m == 1), v + (m == 3)); W = np.where(hor, v, u); e = np.minimum(np.minimum(L, 2 - L), np.minimum(W, 1 - W)) * a * S / P                            # how far from its edge, px
    ci = np.where(hor & (m == 1), i - 1, i); cj = np.where(~hor & (m == 3), j - 1, j); n = 4
    # the same board again a period on: its number has to repeat with the picture
    kx, kz = (ci + cj), (ci - cj); idn = (kx % 4) * 7 + (kz % 4) + np.where(hor, 0, 31); r = np.random.default_rng(3).random(97)[idn % 97]
    c = np.where(hor[..., None], stoneware(S, S, '#cdc3a3', '#e2dabd', 5), stoneware(S, S, '#80603f', '#977552', 9)) * (.955 + .09 * r[..., None]); k = np.clip(e / 1.4, 0, 1); joint = hexc('#8f8468'); save('herring', mix(joint, c, .35 + .65 * k)); save('herring_n', normal(np.clip(e, 0, 3) * .5, .5), 86); return P
def squares(name, size, base_, lite, joint, seed, S=1024, n=2, jw=2.2, tone=.05, fine=.10, dark=1.):
    k, e, r, u, v = tiles(S, S, n, n, jw, seed); c = stoneware(S, S, base_, lite, seed, 5, fine) * (1 - tone / 2 + tone * r[..., :1]); save(name, mix(hexc(joint), c, np.clip(e / 1.2 + .15, 0, 1))); save(name + '_n', normal(np.clip(e, 0, 3) * .5, .5), 86)
def diagonal(S=1024):
    """cream and dark red squares of 60 cm set askew: the stair hall; one period 0.8485 m"""
    P = .6 * 2 ** .5; y, x = np.mgrid[0:S, 0:S].astype(np.float32); X, Z = (x + .5) / S * P, (y + .5) / S * P; i_, j_ = (X + Z) / 2 ** .5 / .6, (X - Z) / 2 ** .5 / .6; i, j = np.floor(i_), np.floor(j_); u, v = i_ - i, j_ - j; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * .6 * S / P; red = ((i + j) % 2) > .5
    f = fbm(S, S, 5, 5, 71, 6, .62); c = np.where(red[..., None], mix(hexc('#5e241c'), hexc('#77352a'), np.clip(f * 1.3 - .1, 0, 1)), mix(hexc('#cfc096'), hexc('#e4d8b4'), np.clip(f * 1.3 - .1, 0, 1))); save('diag', mix(hexc('#7d6c54'), c, np.clip(e / 1.2 + .25, 0, 1)))
def checker(S=512):
    """split tiles of 10 cm, white marble and speckled dark granite by turns, 4 × 4: 0.4174 m"""
    k, e, r, u, v = tiles(S, S, 4, 4, 3, 81); y, x = np.mgrid[0:S, 0:S]; q = ((x * 4 // S) + (y * 4 // S)) % 2 == 1; f = fbm(S, S, 14, 26, 83, 5, .62); g = noise(S, S, 170, 170, 85); h = noise(S, S, 256, 256, 87)
    w = mix(hexc('#d5dcda'), hexc('#f4f6f3'), np.clip(f * 1.6 - .3, 0, 1)); d = mix(hexc('#2c2729'), hexc('#5c5457'), np.clip(f * 1.1 - .15, 0, 1)); d = mix(d, hexc('#a9a2a6'), np.clip((g - .74) * 4, 0, .8)); d = mix(d, hexc('#8f7f86'), np.clip((h - .78) * 4, 0, .5)); c = np.where(q[..., None], d, w); save('checker', mix(hexc('#c9c6b8'), c, np.clip(e / 1.2, 0, 1))); save('checker_n', normal(f * 13 + np.clip(e, 0, 5) * .9, .5), 88)
def ceiling(S=512):
    """panels of 60 × 60 cm in their white bars, two by two; pinholed"""
    k, e, r, u, v = tiles(S, S, 2, 2, 9, 91); g = noise(S, S, 128, 128, 93); c = np.full((S, S, 3), 236, np.float32) * (.985 + .02 * r[..., :1]); c *= 1 - .05 * np.clip((g[..., None] - .72) * 4, 0, 1); bar = np.clip(-e / 1.0 + 1, 0, 1); line = np.exp(-(e - 1.5) ** 2 / 2.2); c = mix(c, hexc('#f4f4f0'), bar); c = c * (1 - .26 * line[..., None]); save('ceiltile', c, 90); save('ceiltile_n', normal(-np.clip(e, 0, 3) * .9, .5), 88)
def granite2(S=512):
    a = noise(S, S, 150, 150, 101); b = noise(S, S, 70, 70, 103); f = fbm(S, S, 5, 5, 105, 4); c = mix(hexc('#5a565c'), hexc('#7b777c'), f); c = mix(c, hexc('#2e2b30'), np.clip((a - .62) * 4, 0, 1)); c = mix(c, hexc('#a59a98'), np.clip((b - .68) * 4, 0, .9)); save('stairstone', c)
def louvre(S=256):
    """the light fitting's grid of bright aluminium: 3 tubes behind it"""
    y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; t = sum(np.exp(-((x - q) / .055) ** 2) for q in (.19, .5, .81)); g = np.abs((y * 8) % 1 - .5) * 2; c = (.50 + .62 * t) * (.62 + .38 * np.clip(g * 1.7, 0, 1)); e = np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)); c = np.where(e < .018, .8, c); save('louvre', np.stack([c * 250, c * 254, c * 255], 2), 90)
def blinds(S=512, n=8):
    """upright slats of teal cloth, 9 cm: 0.72 m; each a little turned, light at its edge"""
    y, x = np.mgrid[0:S, 0:S].astype(np.float32); s = S / n; i = (x // s).astype(int); u = x / s - i; r = np.random.default_rng(7).random(n)[i % n]; w = noise(S, S, 256, 60, 9); c = mix(hexc('#5f968c'), hexc('#8fbdb2'), np.clip(.30 + .5 * u + .25 * (r - .5) + .12 * (w - .5), 0, 1)); c = c * (1 - .55 * np.exp(-((u - .02) / .035) ** 2))[..., None]; save('blinds', c, 88); hm = -np.abs(u - .5) * 6; save('blinds_n', normal(hm, .5), 84)
def frost(S=512):
    """glass with squares of frost stuck on, 17.5 cm and 2 cm apart, 3 × 3: 0.585 m; what is clear lets through"""
    im = np.zeros((S, S, 4), np.float32); im[..., :3] = hexc('#bcd6d2'); t = S / 3; y, x = np.mgrid[0:S, 0:S].astype(np.float32); u, v = x % t, y % t; g = t * .052; a = np.clip(np.minimum(np.minimum(u, t - u), np.minimum(v, t - v)) - g, 0, 1); im[..., 3] = a * 235; tex.save('frost', im, 90)
# ── what is written ──
def plate(name, w, h, bg, lines, px=512, frame=None, q=90):
    """a sign: lines = [(text, font, height as a share of the plate's, y of its middle, colour, x or None: centred)]"""
    H = max(16, int(px * h / w)); im = Image.new('RGB', (px, H), bg); d = ImageDraw.Draw(im)
    for t, f, s, y, c, x in lines:
        F = font(f, max(6, int(H * s))); b = d.textbbox((0, 0), t, font=F); X = (px - (b[2] - b[0])) / 2 - b[0] if x is None else px * x; d.text((X, H * y - (b[3] + b[1]) / 2), t, font=F, fill=c)
    if frame: d.rectangle([0, 0, px - 1, H - 1], outline=frame, width=max(2, px // 90))
    put(name, im, q)
def welcome():
    """the board on the hall's end wall, 4.84 × 1.93 m: brushed sheet with a grid of small holes, the school's name, what it says of itself"""
    W, H = 2048, 817; g = noise(H, W, H / 1.5, 40, 5); y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = 214 + (g - .5) * 10; p = W / 4.84 * .0615; r = np.hypot((x % p) - p / 2, (y % p) - p / 2); c = c * (1 - .62 * np.clip(2.6 - r, 0, 1)); im = Image.fromarray(np.clip(np.stack([c * .985, c, c * 1.015], 2), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    f = font('Montserrat:bold:italic', 118); t1, t2 = 'FPT', 'UNIVERSITY'; w1 = d.textlength(t1 + ' ', font=f); w2 = d.textlength(t2, font=f); x0 = (W - w1 - w2) / 2 - 10; d.text((x0, 205), t1, font=f, fill='#e8702a'); d.text((x0 + w1, 205), t2, font=f, fill='#1f3e92'); d.rectangle([x0, 346, x0 + w1 + w2, 350], fill='#1f3e92')
    f = font('Montserrat:medium', 58); t = 'DREAM OF INNOVATION'; d.text(((W - d.textlength(t, font=f)) / 2, 362), t, font=f, fill='#26304e')
    f = font(SCRIPT, 50)
    for i, t in enumerate(('Trường Đại học FPT là môi trường sáng tạo và đổi mới mang đến cho sinh viên sự trưởng thành', 'về nhân cách và năng lực để có thể đối đầu với mọi thách thức, thích ứng với mọi thay đổi, đi đến', 'thành công, góp phần làm phồn vinh đất nước và thúc đẩy tiến trình của nền kinh tế tri thức')): d.text(((W - d.textlength(t, font=f)) / 2, 505 + i * 62), t, font=f, fill='#26345e')
    put('welcome', im, 90)
SCRIPT = base.WORK + '/fonts/script.ttf'
def paper(d, x, y, w, h, r, kind):
    """a sheet in its sleeve: rows of writing, a list, a table, a poster"""
    c = [(250, 250, 246), (246, 248, 250), (250, 246, 236), (238, 244, 250)][r.integers(4)]; d.rectangle([x, y, x + w, y + h], fill=c, outline=(196, 204, 210))
    if kind == 0:
        d.rectangle([x + w * .2, y + h * .07, x + w * .8, y + h * .10], fill=(60, 66, 80)); q = y + h * .17
        while q < y + h * .9: d.rectangle([x + w * .1, q, x + w * r.uniform(.6, .92), q + max(1, h * .012)], fill=(120, 126, 136)); q += h * .036
    elif kind == 1:
        n = 22; [d.line([x + w * .07, y + h * (.14 + .8 * i / n), x + w * .93, y + h * (.14 + .8 * i / n)], fill=(150, 156, 168), width=1) for i in range(n + 1)]; [d.line([x + w * q, y + h * .14, x + w * q, y + h * .94], fill=(150, 156, 168), width=1) for q in (.07, .17, .55, .75, .93)]; d.rectangle([x + w * .25, y + h * .05, x + w * .75, y + h * .09], fill=(70, 76, 90))
    else:
        a = [(236, 112, 40), (32, 92, 170), (70, 160, 84), (206, 60, 60)][r.integers(4)]; d.rectangle([x, y, x + w, y + h * .34], fill=a); d.rectangle([x + w * .1, y + h * .42, x + w * .9, y + h * .48], fill=(60, 64, 80)); [d.rectangle([x + w * .1, y + h * (.55 + i * .07), x + w * .86, y + h * (.57 + i * .07)], fill=(150, 152, 160)) for i in range(5)]
def board(name, seed, cols=12, rows=3, px=1400, w=2.4, h=1.2, empty=.12, kinds=(.45, .40, .15)):
    """a felt board behind panes, sheets hung on rings row by row"""
    r = np.random.default_rng(seed); H = int(px * h / w); f = noise(H, px, H / 2, px / 2, seed); a = mix(hexc('#0f5aa6'), hexc('#1c74c6'), f); im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); pw = px / w * .19; ph = px / w * .275; gap = (px - cols * pw) / (cols + 1)
    for j in range(rows):
        y = H * .06 + j * (ph + H * .035)
        for i in range(cols):
            if r.random() < empty: continue
            x = gap + i * (pw + gap) + r.normal(0, 2); paper(d, x, y + r.normal(0, 2), pw, ph, r, r.choice(3, p=kinds)); [d.arc([x + pw * q - 4, y - 8, x + pw * q + 4, y + 4], 0, 360, fill=(214, 218, 222), width=2) for q in (.25, .75)]
    put(name, im, 84)
def poster(name, seed, w, h, px=512):
    """a print for the canteen's walls, made up: hills behind hills in the mist, a pale sun, one bough in ink"""
    r = np.random.default_rng(40 + seed); H = int(px * h / w); y, x = np.mgrid[0:H, 0:px].astype(np.float32); pal = [('#efe6d3', '#c9583f', '#5d3b3a', '#e2a24c'), ('#1f2f34', '#d9c79a', '#6f8f7a', '#e7ddc0'), ('#e9ece6', '#3f6f7f', '#24404c', '#d98a5a'), ('#e7c27c', '#a8542c', '#4a2a22', '#f3e3b8'), ('#dfe5da', '#7d9a66', '#36513c', '#d9b24c')][seed % 5]
    a = np.zeros((H, px, 3), np.float32) + hexc(pal[0]); a = mix(a, hexc(pal[3]), np.clip(1 - np.hypot(x - px * r.uniform(.3, .7), y - H * r.uniform(.22, .34)) / (px * .13), 0, 1) ** .25 * .85); n = 5
    for i in range(n):
        l = H * (.42 + .13 * i) + (fbm(8, px, 1, 2.5 + i, seed * 11 + i, 5, .55)[4] - .5) * H * (.42 - .04 * i); k = np.clip((y - l[None]) / 1.6, 0, 1) * np.clip(1.15 - (y - l[None]) / (H * .55), .45, 1); c = hexc(pal[1]) + (hexc(pal[2]) - hexc(pal[1])) * i / (n - 1); a = mix(a, c, k * (.55 + .4 * i / (n - 1)))
    im = Image.fromarray(np.clip(a * (.93 + .14 * fbm(H, px, 60, 60, seed + 5, 3)[..., None]), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); X, Y, A = px * r.uniform(-.02, .1), H * r.uniform(.12, .3), r.uniform(.1, .5)
    for q in range(16): X2, Y2 = X + np.cos(A) * px * .05, Y + np.sin(A) * px * .05; d.line([(X, Y), (X2, Y2)], fill=pal[2], width=max(2, int(px * .016 * (1 - q / 18)))); X, Y, A = X2, Y2, A + r.normal(0, .28); [d.ellipse([X + u - z, Y + v - z, X + u + z, Y + v + z], fill=pal[1] if t else pal[3]) for u, v, z, t in zip(r.normal(0, px * .03, 3), r.normal(0, px * .03, 3), r.uniform(px * .006, px * .018, 3), r.integers(0, 2, 3))]
    put(name, im.filter(ImageFilter.GaussianBlur(.7)), 86)
def prints():
    """five prints for the canteen, made up after the kind that hung there: a lily, bamboo, an abstract, a lotus on black, a twig in a jar"""
    F = lambda im, q, c: cv2.fillPoly(im, [np.round(np.array(q, float) * 16).astype(np.int32)], tuple(float(v) for v in rgb(c)), cv2.LINE_AA, 4)
    def petal(im, x, y, a, l, w, c, c2, vein=None, bend=0.):
        t = np.linspace(0, 1, 22); s = np.sin(np.pi * t ** .8) ** .85 * w / 2; b = a + bend * t; X = x + np.cumsum(np.cos(b)) * l / 22; Y = y + np.cumsum(np.sin(b)) * l / 22; nx, ny = -np.sin(b), np.cos(b); F(im, [*zip(X + nx * s, Y + ny * s), *zip((X - nx * s)[::-1], (Y - ny * s)[::-1])], c); F(im, [*zip(X + nx * s * .25, Y + ny * s * .25), *zip((X - nx * s * .92)[::-1], (Y - ny * s * .92)[::-1])], c2)
        if vein: cv2.polylines(im, [np.round(np.stack([X, Y], 1) * 16).astype(np.int32)], False, tuple(float(v) for v in rgb(vein)), max(1, int(w * .03)), cv2.LINE_AA, 4)
    def ground(w, h, c, seed, px=512, k=.10): H = int(px * h / w); return np.clip(np.tile(hexc(c), (H, px, 1)).astype(np.float32) * (1 - k / 2 + k * fbm(H, px, 9, 7, seed, 5, .55)[..., None]), 0, 255).astype(np.uint8).copy()
    im = ground(.52, .72, '#eeece4', 1); H, W = im.shape[:2]; [F(im, [(W * a, H * b), (W * (a + .035), H * b), (W * (a + .035), H), (W * a, H)], '#1d1c20') for a, b in ((.12, .42), (.22, .55), (.31, .36), (.70, .62))]
    for cx, cy, s in ((.55, .30, 1.), (.40, .66, .66)): [petal(im, W * cx, H * cy, i * 1.047 + .3, W * .36 * s, W * .15 * s, '#d9527f', '#eb8aa9', '#a82f5c', .25) for i in range(6)]; [cv2.line(im, (int(W * cx), int(H * cy)), (int(W * cx + np.cos(i) * W * .12 * s), int(H * cy + np.sin(i) * W * .12 * s)), (214, 180, 70), 3, cv2.LINE_AA) for i in range(6)]
    [petal(im, W * .60, H * .95, a, W * .42, W * .09, '#3f6f42', '#5c8f55', None, .3) for a in (-1.9, -1.3, -.8)]; put('print0', Image.fromarray(im))
    im = ground(.42, .95, '#b9d3cf', 2, 384); H, W = im.shape[:2]
    for x, w, c in ((.24, .07, '#5f8f6a'), (.52, .09, '#3f7455'), (.78, .05, '#7fa784')):
        F(im, [(W * x, 0), (W * (x + w), 0), (W * (x + w + .02), H), (W * (x + .02), H)], c); [cv2.line(im, (int(W * (x - .005)), int(H * y)), (int(W * (x + w + .012)), int(H * y)), (226, 236, 214), 4, cv2.LINE_AA) for y in np.arange(.08 + x * .2, 1, .19)]
    [petal(im, W * x, H * y, a, W * .42, W * .075, '#2f5f45', '#4a8060', None, .2) for x, y, a in ((.3, .22, .5), (.55, .3, 2.4), (.58, .52, .4), (.28, .62, 1.0), (.8, .15, 2.6))]; put('print1', Image.fromarray(im))
    im = ground(.75, .5, '#a9aca6', 3, 640); H, W = im.shape[:2]; r = np.random.default_rng(8)
    for i in range(420): x, y = r.uniform(0, W), r.uniform(0, H); q = r.uniform(4, 11); cv2.ellipse(im, (int(x), int(y)), (int(q), int(q * .6)), r.uniform(0, 180), 0, 360, (38, 36, 38) if i % 2 else (222, 220, 210), -1, cv2.LINE_AA)
    t = np.linspace(0, 1, 60)
    for c, o, w, f in (('#b8382c', .30, .20, 1.), ('#2f8f94', .56, .16, -1.), ('#e6dcc0', .47, .035, .2)): Y = H * (o + .13 * f * np.sin(t * 5.6)); F(im, [*zip(t * W, Y - H * w * (.4 + .6 * np.sin(np.pi * t))), *zip((t * W)[::-1], (Y + H * w * (.4 + .6 * np.sin(np.pi * t)))[::-1])], c)
    put('print2', Image.fromarray(im))
    im = ground(.85, .55, '#15181a', 4, 640, .5); H, W = im.shape[:2]; F(im, [(W * .49, H * .55), (W * .515, H * .55), (W * .56, H), (W * .53, H)], '#4c7048'); cv2.ellipse(im, (int(W * .2), int(H * .86)), (int(W * .19), int(H * .10)), -6, 0, 360, (42, 74, 52), -1, cv2.LINE_AA); cv2.ellipse(im, (int(W * .84), int(H * .80)), (int(W * .15), int(H * .08)), 8, 0, 360, (52, 86, 58), -1, cv2.LINE_AA)
    for n, l, w, c, c2, e in ((9, .27, .13, '#cfcfbe', '#e9e8dc', .0), (7, .22, .12, '#deded0', '#f6f5ec', .1), (5, .16, .10, '#efeee2', '#fffef8', .2)): [petal(im, W * .5, H * (.60 - .02 * e), -np.pi / 2 + (i - (n - 1) / 2) * (2.7 - e * 4) / n, W * l, W * w, c, c2, None, 0.) for i in sorted(range(n), key=lambda q: -abs(q - (n - 1) / 2))]
    cv2.ellipse(im, (int(W * .5), int(H * .50)), (int(W * .03), int(H * .03)), 0, 0, 360, (222, 190, 90), -1, cv2.LINE_AA); put('print3', Image.fromarray(im))
    im = ground(.3, .9, '#d9b56a', 5, 320, .16); H, W = im.shape[:2]; t = np.linspace(0, 1, 40); s = W * (.10 + .16 * np.sin(np.pi * np.clip(t, .05, .97) ** .75)); F(im, [*zip(W * .5 - s, H * (.62 + .30 * t)), *zip((W * .5 + s)[::-1], (H * (.62 + .30 * t))[::-1])], '#3b3230'); x, y, a = W * .5, H * .62, -1.4; r = np.random.default_rng(3)
    for i in range(26): X, Y = x + np.cos(a) * W * .085, y + np.sin(a) * W * .085; cv2.line(im, (int(x), int(y)), (int(X), int(Y)), (58, 40, 34), max(2, 7 - i // 5), cv2.LINE_AA); x, y = X, Y; a = -1.5 + r.normal(0, .5); i % 2 and cv2.circle(im, (int(x + r.normal(0, 16)), int(y + r.normal(0, 12))), int(r.uniform(6, 12)), (190, 62, 48) if i % 4 == 1 else (240, 226, 200), -1, cv2.LINE_AA)
    put('print4', Image.fromarray(im))
def menus():
    B, M = 'Montserrat:bold', 'Montserrat:medium'
    plate('menu', 1.7, .46, '#f3ead2', [('THỰC ĐƠN HÔM NAY', B, .2, .2, '#b0392a', None), ('CƠM SUẤT   ·   RAU   ·   CANH   ·   THỊT KHO   ·   CÁ RÁN', M, .115, .52, '#3b332c', None), ('BÚN   ·   PHỞ   ·   MÌ XÀO', M, .115, .77, '#3b332c', None)], 1024); plate('menu2', 1.7, .46, '#2f6f4a', [('CĂNG TIN', B, .34, .4, '#ffffff', None), ('ĐỒ UỐNG   ·   BÁNH MÌ   ·   SỮA CHUA', M, .125, .76, '#e8f2ea', None)], 1024)
    plate('sign_can', 1.1, .36, '#1d2c50', [('CĂNG TIN · CANTEEN', B, .24, .3, '#ffffff', None), ('← LỚP HỌC       CẦU THANG →', M, .17, .70, '#d4dcec', None)], 640); plate('house2', .3, .42, '#f6f6f1', [('THÔNG BÁO', B, .07, .13, '#33424c', None), *[('— ' * 8, M, .035, .27 + i * .075, '#66757d', None) for i in range(8)]], 256, '#c9b27a')
def wallpaint(W=1536, H=820):
    """students' painting on a cream wall, made up here in the manner and the colours of the one that was there: pipes outlined in yellow, wheels, an arrow, clouds"""
    s = 2; im = Image.new('RGB', (W * s, H * s), '#efecd6'); d = ImageDraw.Draw(im); r = np.random.default_rng(12); Q = lambda P: [(x * W * s, y * H * s) for x, y in P]
    def pipe(P, w, c):
        for k, col in ((1.55, '#e8c832'), (1.0, c)): d.line(Q(P), fill=col, width=int(w * k * s), joint='curve'); [d.ellipse([x * W * s - w * k * s / 2, y * H * s - w * k * s / 2, x * W * s + w * k * s / 2, y * H * s + w * k * s / 2], fill=col) for x, y in P]
    for a, w, c in (([(.06, .82), (.06, .30), (.22, .30), (.22, .55)], 46, '#2b6aa3'), ([(.14, .30), (.14, .12), (.33, .12)], 34, '#2f8f86'), ([(.33, .80), (.33, .42), (.47, .42), (.47, .20), (.60, .20)], 44, '#3b62a8'), ([(.60, .20), (.60, .62), (.74, .62)], 40, '#2b6aa3'), ([(.74, .82), (.74, .34), (.90, .34), (.90, .70)], 46, '#2f7fa6'), ([(.47, .70), (.60, .84)], 30, '#6a4f9a')): pipe(a, w, c)
    for x, y, R, c in ((.26, .74, .055, '#d9534a'), (.41, .62, .035, '#e58a2f'), (.53, .56, .05, '#3f9f6a'), (.67, .42, .042, '#d9534a'), (.82, .76, .06, '#e8a72f'), (.95, .20, .045, '#4f7fc4'), (.40, .88, .03, '#e8c832')):
        for k, col in ((1, '#27406e'), (.82, c), (.5, '#f2efdc'), (.26, '#27406e')): q = R * W * s * k; d.ellipse([x * W * s - q, y * H * s - q, x * W * s + q, y * H * s + q], fill=col)
    for x, y in ((.80, .13), (.27, .20), (.52, .06)): [d.ellipse([(x + a) * W * s - b * s, (y + e) * H * s - b * s, (x + a) * W * s + b * s, (y + e) * H * s + b * s], outline='#5fa8c8', width=7 * s) for a, e, b in ((0, 0, 34), (.03, -.02, 42), (.065, .005, 32))]
    im = im.resize((W, H), Image.LANCZOS); a = np.asarray(im).astype(np.float32) * (.95 + .1 * fbm(H, W, 8, 12, 5, 4)[..., None]); save('wallpaint', a, 86)
def banner(W=2048, H=1160):
    """the cloth of the defence in August 2012, 4.6 × 2.6 m: orange, the words as they were, its picture made up"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip(y / H + .15 * np.sin(x / W * 3), 0, 1); a = mix(hexc('#f0912c'), hexc('#dc5c1c'), t); ray = np.clip(np.cos(np.arctan2(y - H * 1.1, x - W * .2) * 22) * 3, 0, 1); a = mix(a, hexc('#f6b35a'), ray * .16 * (1 - t * .5)); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); top = int(H * .175); d.rectangle([0, 0, W, top], fill='#f5f4ef')
    f = font('Montserrat:bold:italic', 60); d.text((90, 52), 'FPT', font=f, fill='#e8702a'); d.text((90 + d.textlength('FPT ', font=f), 52), 'University', font=f, fill='#1f3e92'); f = font('Montserrat:medium', 36); t = 'BỘ GIÁO DỤC VÀ ĐÀO TẠO'; d.text((W - 90 - d.textlength(t, font=f), 36), t, font=f, fill='#5a5a5a'); f = font('Montserrat:bold', 54); t = 'TRƯỜNG ĐẠI HỌC FPT'; d.text((W - 90 - d.textlength(t, font=f), 88), t, font=f, fill='#2a2a2a')
    f = font('Montserrat:extrabold', 150); d.text((170, 300), 'LỄ BẢO VỆ', font=f, fill='#ffffff'); d.text((170, 470), 'ĐỒ ÁN TỐT NGHIỆP', font=f, fill='#ffffff'); f = font('Montserrat:bold', 76); d.text((170, 670), 'NGÀNH KỸ THUẬT PHẦN MỀM', font=f, fill='#4a2410'); f = font('Montserrat:medium', 52); d.text((170, 790), 'Hà Nội, tháng 8 năm 2012', font=f, fill='#4a2410')
    for i, (X, S) in enumerate(((1360, 1.), (1560, 1.18), (1770, 1.05), (1950, .9))):                                          # four in cap and gown, as shapes
        Y = H - 250 * S + 60; c = ('#b8271c', '#c4321f'); q = c[i % 2]; d.polygon([(X - 120 * S, H + 5), (X - 70 * S, Y + 40 * S), (X + 70 * S, Y + 40 * S), (X + 120 * S, H + 5)], fill=q); d.ellipse([X - 44 * S, Y - 66 * S, X + 44 * S, Y + 36 * S], fill=q); d.polygon([(X - 86 * S, Y - 66 * S), (X, Y - 100 * S), (X + 86 * S, Y - 66 * S), (X, Y - 34 * S)], fill=q)
    put('banner', im, 88)
def screens():
    a = np.zeros((576, 768, 3), np.float32); y, x = np.mgrid[0:576, 0:768].astype(np.float32); a[:] = mix(hexc('#1f6fa8'), hexc('#8fd0e8'), np.clip(1 - y / 576 + .2 * np.sin(x / 768 * 3), 0, 1)); im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); f = font('Montserrat:bold', 44); d.text((60, 60), 'Bài thuyết trình nhóm', font=f, fill='#ffffff'); f = font('Montserrat:medium', 27)
    for i, t in enumerate(('1.  Giới thiệu đề tài', '2.  Khảo sát', '3.  Kết quả', '4.  Hỏi và đáp')): d.text((90, 170 + i * 58), t, font=f, fill='#f2fafc')
    d.rounded_rectangle([470, 180, 700, 420], 14, fill='#e9f6fa'); [d.rectangle([500 + i * 46, 395 - h, 530 + i * 46, 395], fill=c) for i, (h, c) in enumerate(((60, '#e8702a'), (110, '#2f8f5a'), (150, '#1f3e92'), (185, '#d9534a')))]; put('slide', im, 88)
def signs():
    M, B, N = 'Montserrat:medium', 'Montserrat:bold', '#1d2c50'
    plate('sign_lobby', .62, .34, N, [('LỄ TÂN · RECEPTION', B, .15, .22, '#e8ecf4', None), ('PHÒNG DỊCH VỤ SINH VIÊN', M, .115, .46, '#d4dcec', None), ('PHÒNG ĐÀO TẠO', M, .115, .64, '#d4dcec', None), ('LỚP HỌC · CLASSROOMS', M, .115, .82, '#d4dcec', None)])
    plate('sign_dvsv', .5, .2, '#25459c', [('STUDENT SERVICES CENTER', M, .165, .27, '#e8ecf4', None), ('DỊCH VỤ SINH VIÊN', B, .26, .64, '#ffffff', None)], 384); plate('sign_hall', .7, .4, '#2a3350', [('TẦNG 1', B, .2, .2, '#e8ecf4', None), ('← LỚP HỌC', M, .14, .48, '#d4dcec', None), ('CẦU THANG →', M, .14, .7, '#d4dcec', None)], 384)
    # which way out: green on black, lit
    im = Image.new('RGB', (384, 160), '#04120c'); d = ImageDraw.Draw(im); d.text((26, 58), 'EXIT', font=font(B, 58), fill='#3ef08c'); d.polygon([(268, 64), (322, 64), (322, 44), (366, 82), (322, 120), (322, 100), (268, 100)], fill='#3ef08c'); d.rounded_rectangle([190, 26, 252, 134], 4, outline='#3ef08c', width=5); d.ellipse([212, 38, 228, 54], fill='#3ef08c'); d.line([(219, 56), (216, 88), (204, 116)], fill='#3ef08c', width=8); d.line([(216, 88), (232, 104), (236, 122)], fill='#3ef08c', width=8); d.line([(200, 74), (219, 64), (238, 76)], fill='#3ef08c', width=6); put('exit', im, 90)
    # the building's list of floors by the stair; on the glass, read from the stair's side
    im = Image.new('RGB', (420, 520), '#e9ecee'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 420, 82], fill='#e2622a'); d.text((22, 20), 'DETECH', font=font(B, 40), fill='#ffffff'); [(d.rectangle([20, 112 + i * 98, 78, 168 + i * 98], fill='#e2622a'), d.text((37, 116 + i * 98), str(4 - i), font=font(B, 38), fill='#ffffff'), d.rectangle([88, 112 + i * 98, 400, 168 + i * 98], fill='#c9ced4'), d.text((100, 126 + i * 98), t, font=font(M, 22), fill='#30343c')) for i, t in enumerate(('VĂN PHÒNG', 'TRƯỜNG ĐẠI HỌC FPT', 'TRƯỜNG ĐẠI HỌC FPT', 'TRƯỜNG ĐẠI HỌC FPT'))]; put('floors', im, 88)
    im = Image.new('RGBA', (512, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font('Montserrat:bold:italic', 52); w = d.textlength('FPT UNIVERSITY', font=f); x = (512 - w) / 2; d.text((x, 34), 'FPT', font=f, fill='#e8702a'); d.text((x + d.textlength('FPT ', font=f), 34), 'UNIVERSITY', font=f, fill='#1f3e92'); f = font(B, 36); t = 'TRƯỜNG ĐẠI HỌC FPT'; d.text(((512 - d.textlength(t, font=f)) / 2, 126), t, font=f, fill='#1f2f6e'); d.rectangle([20, 200, 492, 240], fill='#e2622a'); puta('glassname', im, 90)
    plate('nosmoking', .2, .3, '#5a7f92', [('KHÔNG', B, .1, .74, '#e8f0f4', None), ('HÚT THUỐC', B, .1, .87, '#e8f0f4', None)], 200); im = Image.open(base.TEX + '/nosmoking.webp'); d = ImageDraw.Draw(im); d.ellipse([40, 30, 160, 150], outline='#e8f0f4', width=12); d.rectangle([62, 84, 138, 98], fill='#e8f0f4'); d.line([(60, 50), (140, 130)], fill='#e8f0f4', width=11); put('nosmoking', im, 88)
    for n in ('102', '103', '104', '125', '127', '225', '226'):                          # an oval of orange red over each door, as one shows in his pictures of the hall
        im = Image.new('RGBA', (256, 176), (200, 72, 30, 0)); d = ImageDraw.Draw(im); d.ellipse([3, 3, 252, 172], fill=(200, 72, 30, 255), outline=(150, 48, 20, 255), width=4); f = font(B, 84); w = d.textlength(n, font=f); bb = d.textbbox((0, 0), n, font=f); d.text(((256 - w) / 2, 88 - (bb[1] + bb[3]) / 2), n, font=f, fill=(255, 244, 234, 255)); puta('no' + n, im, 90)
    plate('sign_up', .7, .4, '#2a3350', [('TẦNG 2', B, .2, .2, '#e8ecf4', None), ('← LỚP HỌC', M, .14, .48, '#d4dcec', None), ('CẦU THANG →', M, .14, .7, '#d4dcec', None)], 384)
    plate('house', .45, .7, '#f4f6f2', [('NỘI QUY', B, .06, .1, '#c8402c', None), *[('— ' * 9, M, .03, .2 + i * .062, '#5a6a72', None) for i in range(12)]], 320, '#8fa8a0')
def whiteboard(): a = np.full((512, 1024, 3), 1., np.float32) * hexc('#e9f0ee'); f = fbm(512, 1024, 4, 7, 21, 5, .6); save('whiteboard', a * (.955 + .07 * f[..., None]), 90)
def dial(S=256):
    im = Image.new('RGB', (S * 2, S * 2), '#f5f6f4'); d = ImageDraw.Draw(im); c = S
    for i in range(60): a = i * np.pi / 30; r0 = .84 if i % 5 else .76; d.line([(c + np.sin(a) * S * r0, c - np.cos(a) * S * r0), (c + np.sin(a) * S * .9, c - np.cos(a) * S * .9)], fill='#22262c', width=3 if i % 5 else 8)
    f = font('Montserrat:medium', 52); [d.text((c + np.sin(i * np.pi / 6) * S * .62 - d.textlength(str(i), font=f) / 2, c - np.cos(i * np.pi / 6) * S * .62 - 34), str(i), font=f, fill='#22262c') for i in range(1, 13)]; put('dial', im.resize((S, S), Image.LANCZOS), 90)
def vasepaint(W=1024, H=512):
    """celadon with blue flowers brushed low round it"""
    r = np.random.default_rng(5); f = fbm(H, W, 6, 10, 3, 5, .6); a = mix(hexc('#a9c8bd'), hexc('#c6dcd2'), f); im = Image.fromarray(a.astype(np.uint8)); L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(60):
        x = r.uniform(0, W); y = H * r.uniform(.60, .80); R = r.uniform(12, 34); c = [(38, 62, 150, 200), (52, 84, 176, 170), (26, 40, 110, 215)][r.integers(3)]; n = 5
        for dx in (-W, 0, W): [d.ellipse([x + dx + np.cos(i * 1.257) * R * .6 - R * .42, y + np.sin(i * 1.257) * R * .5 - R * .34, x + dx + np.cos(i * 1.257) * R * .6 + R * .42, y + np.sin(i * 1.257) * R * .5 + R * .34], fill=c) for i in range(n)]
    for k in range(46): x, y = r.uniform(0, W), H * r.uniform(.34, .66); a_ = r.uniform(-.9, .9); l = r.uniform(24, 70); d.line([(x, y), (x + np.sin(a_) * l, y - np.cos(a_) * l)], fill=(70, 128, 104, 120), width=int(r.uniform(5, 14)))
    im.paste(L.filter(ImageFilter.GaussianBlur(1.6)), (0, 0), L.filter(ImageFilter.GaussianBlur(1.6))); put('vasepaint', im, 88)
def leaves():
    """single leaves, each filling its own strip (its tip to the right): dieffenbachia, dracaena, zamioculcas, a palm's leaflet; petal of a lily"""
    W, H = 1024, 256; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W, (y / H - .5) * 2
    vein = np.exp(-(v / .035) ** 2); rib = .5 + .5 * np.cos((u * 26 - np.abs(v) * 7) * 2 * np.pi / 1.); f = fbm(H, W, 6, 20, 31, 5, .62)
    k = np.clip((.62 - np.abs(v) - .25 * (f - .5) - .16 * rib) * 3.2, 0, 1); a = mix(hexc('#28662a'), hexc('#cde070'), k * np.clip(1.3 - u, 0, 1) ** .3); a = mix(a, hexc('#e6f0a6'), vein * .8); save('dieff', a * (.90 + .16 * f[..., None]), 88)
    a = mix(hexc('#1f5226'), hexc('#3f7f36'), np.clip(f + .25 * np.cos(v * 40), 0, 1)); a = mix(a, hexc('#7fae5c'), vein * .5); save('dracaena', a, 88); a = mix(hexc('#23642a'), hexc('#4b9238'), np.clip(f * 1.1, 0, 1)); a = mix(a, hexc('#93c268'), vein * .45); save('zzleaf', a, 88); a = mix(hexc('#dbe4a6'), hexc('#fffcea'), np.clip(u * 1.5 + .1 + .1 * (f - .5), 0, 1)); a = mix(a, hexc('#c9d898'), vein * .5 * np.clip(1 - u, 0, 1)); save('petal', a, 90)
def pebbles(S=512):
    """white pebbles, 0.45 m"""
    r = np.random.default_rng(9); P = r.random((900, 2)) * S; hm = np.full((S, S), -9e9, np.float32); idx = np.zeros((S, S), int); y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    for i, (a, b) in enumerate(P):
        R1, R2, t = r.uniform(9, 15), r.uniform(7, 11), r.uniform(0, 3.14); z = r.uniform(0, 5)
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                X, Y = x - a - dx, y - b - dy
                if abs(a + dx - S / 2) > S / 2 + 20 or abs(b + dy - S / 2) > S / 2 + 20: continue
                q = ((X * np.cos(t) + Y * np.sin(t)) / R1) ** 2 + ((-X * np.sin(t) + Y * np.cos(t)) / R2) ** 2; h = np.where(q < 1, z + 8 * np.sqrt(np.clip(1 - q, 0, 1)), -9e9); w = h > hm; hm[w] = h[w]; idx[w] = i
    hm = np.maximum(hm, -4); c = r.uniform(.78, 1., 900)[idx][..., None] * np.array([238, 236, 226]); c = c * np.clip(.74 + hm / 26, .62, 1)[..., None]; save('pebbles', c, 86); save('pebbles_n', normal(hm, .45), 86)
def cabinets(): save('oakveneer', wood(512, 1024, '#c79a58', '#a97c3e', '#dcb678', 41, (1.2, .6), 10, .45, .5)); save('brownveneer', wood(512, 1024, '#7c3a1e', '#5f2a15', '#96502c', 42, (1.2, .6), 9, .5, .6)); save('benchwood', wood(512, 1024, '#c06a2c', '#a4551f', '#d8853f', 43, (1.2, .6), 7, .35, .5))
def basket(S=512):
    """the counters' front: squares of veneer, their grain by turns up and across, 0.6 m"""
    a = wood(S, S, '#8a4c26', '#6d3819', '#a4623a', 45, (.6, .6), 9, .3, .5); b = np.rot90(a).copy(); y, x = np.mgrid[0:S, 0:S]; q = ((x * 6 // S) + (y * 6 // S)) % 2 == 1; save('basket', np.where(q[..., None], a, b * .92), 86)
ALL = dict(herring=herring, floors=lambda: (squares('redtile', 1.2, '#74402f', '#8f543f', '#a5806b', 11), squares('greytile', 1.2, '#7f7b73', '#95918a', '#b4b0a6', 12, tone=.035), squares('darktile', .8, '#74767a', '#888a8c', '#a5a5a0', 13, tone=.04)), diagonal=diagonal, checker=checker, ceiling=ceiling, granite=granite2, louvre=louvre, blinds=blinds, frost=frost, welcome=welcome, boards=lambda: (board('board1', 1), board('board2', 2, kinds=(.2, .65, .15)), board('board3', 3, 9, 2, w=1.8, h=.9, px=1100, empty=.3, kinds=(.3, .1, .6))), posters=lambda: [poster(f'poster{i}', i, *q) for i, q in enumerate(((.5, .7), (.7, .5), (.3, .9), (.5, .5), (.6, .8)))], prints=prints, menus=menus, wallpaint=wallpaint, banner=banner, screens=screens, signs=signs, whiteboard=whiteboard, dial=dial, vase=vasepaint, leaves=leaves, pebbles=pebbles, woods=lambda: (cabinets(), basket(), tex.woods()), paint=tex.paint, cloths=tex.cloths)
if __name__ == '__main__':
    for n in (sys.argv[1:] or ALL): ALL[n](); print(n, end=' ', flush=True)
    print()
