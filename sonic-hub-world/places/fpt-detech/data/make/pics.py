"""Pictures the school's rooms wear, drawn here. Sizes in metres beside each; the floors' patterns were read off his pictures of 28 April 2009 laid flat
(EVIDENCE.md): boards of 60 × 30 cm in a herringbone set askew, 60 cm squares, 10.4 cm split tiles. Names stand in plain letters, no mark is drawn;
what hangs on the walls is made up here, not copied."""
import base, tex, math, numpy as np, cv2, sys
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
    put('print4', Image.fromarray(im)); prints2(F, petal, ground)
def prints2(F, petal, ground):
    """what else hung in the long canteen and in the office by the stair, made up after its kind: a figure in grey, a long-necked jar, a twig with a heart, squares of blue and gold, green over white, orange strokes,
    a pink one, a gilt scroll, three little ones in a frame, a tree of paper leaves over a board, blue hills"""
    im = ground(.38, .52, '#6d776f', 21, 384, .5); H, W = im.shape[:2]; cv2.ellipse(im, (int(W * .5), int(H * .34)), (int(W * .15), int(H * .13)), 0, 0, 360, (206, 208, 198), -1, cv2.LINE_AA); F(im, [(W * .3, H), (W * .36, H * .55), (W * .5, H * .47), (W * .66, H * .56), (W * .74, H)], '#c9cdc2'); cv2.ellipse(im, (int(W * .47), int(H * .30)), (int(W * .19), int(H * .16)), 0, 150, 390, (34, 36, 34), -1, cv2.LINE_AA); put('print5', Image.fromarray(im))
    im = ground(.19, .82, '#e9e6da', 22, 256); H, W = im.shape[:2]; F(im, [(0, 0), (W, 0), (W, H * .12), (0, H * .12)], '#1e3a34'); F(im, [(0, H * .88), (W, H * .88), (W, H), (0, H)], '#1e3a34'); t = np.linspace(0, 1, 40); q = W * (.035 + .15 * np.clip((t - .55) / .45, 0, 1) ** 1.5 * np.sqrt(np.clip(1.02 - t, 0, 1) / .3).clip(0, 1)); F(im, [*zip(W * .5 - q, H * (.2 + .5 * t)), *zip((W * .5 + q)[::-1], (H * (.2 + .5 * t))[::-1])], '#8a5a3a'); put('print6', Image.fromarray(im))
    im = ground(.29, .82, '#b9dde0', 23, 300); H, W = im.shape[:2]; F(im, [(0, 0), (W, 0), (W, H * .36), (0, H * .36)], '#e8eeea'); [cv2.line(im, (int(W * a), int(H * b)), (int(W * c), int(H * d)), (52, 46, 44), 4, cv2.LINE_AA) for a, b, c, d in ((.2, .34, .75, .05), (.45, .2, .8, .24), (.38, .24, .25, .08))]; [cv2.circle(im, (int(W * a), int(H * b)), 7, (190, 70, 78), -1, cv2.LINE_AA) for a, b in ((.75, .06), (.8, .24), (.27, .09), (.58, .14))]; cv2.circle(im, (int(W * .4), int(H * .55)), int(W * .115), (150, 44, 52), -1, cv2.LINE_AA); cv2.circle(im, (int(W * .6), int(H * .55)), int(W * .115), (150, 44, 52), -1, cv2.LINE_AA); F(im, [(W * .295, H * .57), (W * .705, H * .57), (W * .5, H * .68)], '#962c34'); put('print7', Image.fromarray(im))
    im = ground(.5, .5, '#1f2f58', 24, 400); H, W = im.shape[:2]; r = np.random.default_rng(5); [F(im, [(W * (.06 + i * .31), H * (.06 + j * .31)), (W * (.32 + i * .31), H * (.06 + j * .31)), (W * (.32 + i * .31), H * (.32 + j * .31)), (W * (.06 + i * .31), H * (.32 + j * .31))], ['#c9a23c', '#2f5f9a', '#e0c878', '#3a3f55'][int(r.integers(4))]) for i in range(3) for j in range(3)]; put('print8', Image.fromarray(im))
    im = ground(.36, .52, '#eef0ea', 25, 360); H, W = im.shape[:2]; F(im, [(W * .08, H * .06), (W * .92, H * .06), (W * .92, H * .5), (W * .08, H * .5)], '#3f9a55'); [petal(im, W * a, H * b, c, W * .3, W * .1, '#8fce8a', '#b9e2a8') for a, b, c in ((.3, .4, -1.2), (.5, .42, -1.6), (.7, .4, -2.0))]; [cv2.line(im, (int(W * .15), int(H * y)), (int(W * .85), int(H * y)), (150, 160, 150), 3, cv2.LINE_AA) for y in (.6, .68, .76, .84)]; put('print9', Image.fromarray(im))
    im = ground(.62, .5, '#c8451f', 26, 480, .3); H, W = im.shape[:2]; [petal(im, W * a, H * b, c, W * l, W * w, k_, k2, None, .9) for a, b, c, l, w, k_, k2 in ((.15, .75, -.9, .7, .12, '#f0a44a', '#f8c87a'), (.85, .8, -2.2, .6, .10, '#f4e0b0', '#fff2d2'), (.3, .3, .3, .5, .07, '#7a1f16', '#9a2f20'))]; put('print10', Image.fromarray(im))
    im = ground(.6, .55, '#d8466f', 27, 480, .3); H, W = im.shape[:2]; F(im, [(0, 0), (W, 0), (W, H * .3), (0, H * .45)], '#3fa0a8'); [cv2.circle(im, (int(W * a), int(H * b)), int(W * q), rgb(c), -1, cv2.LINE_AA) for a, b, q, c in ((.3, .66, .14, '#f4e8d8'), (.3, .66, .08, '#2c2a30'), (.68, .72, .11, '#f0c23c'), (.72, .3, .09, '#e8e2d2'))]; put('print11', Image.fromarray(im))
    im = ground(.27, .95, '#c9a04e', 28, 256, .5); H, W = im.shape[:2]; r2 = np.random.default_rng(9); x, y, a = W * .5, H * .06, 0.; pts = []      # (a gilt scroll: loops of ink above, a ball of red twigs, a hand held up under it)
    for t in np.linspace(0, 1, 260): pts.append((W * (.5 + .30 * np.sin(t * 21) * (.6 + .4 * np.sin(t * 7))), H * (.05 + .30 * t + .035 * np.cos(t * 21 * 1.0))))
    cv2.polylines(im, [np.round(np.array(pts) * 16).astype(np.int32)], False, (38, 28, 22), 5, cv2.LINE_AA, 4)
    for i in range(34): a, b = r2.uniform(0, 6.28, 2); c = (W * .5, H * .53); R_ = W * .30; cv2.line(im, (int(c[0] + R_ * np.cos(a)), int(c[1] + R_ * np.sin(a))), (int(c[0] + R_ * np.cos(b)), int(c[1] + R_ * np.sin(b))), (168, 40, 34) if i % 3 else (232, 214, 190), 5, cv2.LINE_AA)
    F(im, [(W * .40, H * .97), (W * .40, H * .80), (W * .30, H * .72), (W * .34, H * .69), (W * .46, H * .75), (W * .44, H * .65), (W * .51, H * .65), (W * .55, H * .74), (W * .62, H * .67), (W * .68, H * .69), (W * .60, H * .80), (W * .58, H * .97)], '#e9ddc6'); cv2.rectangle(im, (0, 0), (W - 1, H - 1), (28, 24, 22), 9); put('print12', Image.fromarray(im))
    im = ground(1.05, .5, '#56625f', 29, 800, .1); H, W = im.shape[:2]
    for i in range(3): x = W * (.06 + i * .305); F(im, [(x, H * .16), (x + W * .27, H * .16), (x + W * .27, H * .84), (x, H * .84)], '#f0efe8'); cv2.line(im, (int(x + W * .1), int(H * .74)), (int(x + W * (.15 + .03 * i)), int(H * .3)), (70, 60, 52), 5, cv2.LINE_AA); [petal(im, x + W * (.13 + .02 * i), H * (.34 + .1 * j), -2.6 + j * 1.1, W * .055, W * .02, '#a8443a', '#c8685a') for j in range(4)]
    put('print13', Image.fromarray(im))
    im = ground(.8, .55, '#2f7a34', 33, 600, .4); H, W = im.shape[:2]; F(im, [(0, 0), (W * .52, 0), (W * .47, H * .5), (W * .53, H), (0, H)], '#b8281f'); [cv2.ellipse(im, (int(W * a), int(H * b)), (int(W * c), int(H * d)), e, 0, 360, rgb(f_), -1, cv2.LINE_AA) for a, b, c, d, e, f_ in ((.24, .55, .17, .30, 0, '#3f8f3a'), (.24, .50, .09, .17, 0, '#d8442c'), (.76, .52, .17, .30, 0, '#c02c22'), (.76, .47, .09, .17, 0, '#58a848'), (.5, .5, .035, .42, 4, '#16201a'))]; [cv2.ellipse(im, (int(W * a), int(H * .5)), (int(W * (.05 + .03 * i)), int(H * (.10 + .05 * i))), 0, 200, 340, (20, 26, 20), 4, cv2.LINE_AA) for a in (.24, .76) for i in range(4)]; put('print14', Image.fromarray(im))
    im = ground(1.25, .5, '#3a2a1c', 34, 900, .5); H, W = im.shape[:2]; [F(im, [(W * a, H), (W * a, H * b), (W * (a + c / 2), H * (b - .10)), (W * (a + c), H * b), (W * (a + c), H)], d) for a, b, c, d in ((.04, .55, .10, '#8a6a3e'), (.15, .42, .09, '#6f5230'), (.27, .60, .13, '#a07c48'), (.43, .48, .08, '#7a5a34'), (.55, .62, .14, '#8f6c3e'), (.72, .40, .09, '#6a4e2e'), (.84, .56, .12, '#9a7644'))]; [cv2.line(im, (int(W * x), int(H * .66)), (int(W * x), int(H * .80)), (30, 22, 14), 5, cv2.LINE_AA) for x in np.arange(.06, .97, .045)]; cv2.circle(im, (int(W * .62), int(H * .22)), int(H * .10), rgb('#d9b878'), -1, cv2.LINE_AA); put('print15', Image.fromarray(im))
    im = ground(1.25, 2.45, '#eceae2', 30, 640, .04); H, W = im.shape[:2]; cv2.line(im, (int(W * .5), int(H * .36)), (int(W * .5), int(H * .02)), (110, 74, 48), 12, cv2.LINE_AA)
    for i in range(46): a = r.uniform(-2.9, -.25); q = r.uniform(.05, .36); c = ['#d8322c', '#e87a28', '#f0c02e', '#4fae48', '#e4506a', '#8fc44a'][int(r.integers(6))]; petal(im, W * .5 + np.cos(a) * W * q * 1.05, H * .27 + np.sin(a) * H * q * .62, a + r.normal(0, .5), W * .16, W * .09, c, c)
    F(im, [(W * .06, H * .41), (W * .94, H * .41), (W * .94, H * .97), (W * .06, H * .97)], '#2f7fc4'); d = ImageDraw.Draw(q := Image.fromarray(im)); [paper(d, W * (.12 + (i % 4) * .20), H * (.44 + (i // 4) * .17), W * .16, H * .145, r, 'list' if i % 3 else 'photo') for i in range(12)]; put('tree', q)
    im = ground(1.3, .85, '#c9d6de', 31, 900, .12); H, W = im.shape[:2]; x = np.linspace(0, 1, 90)
    for y, a, c in ((.42, .16, '#9fb2bf'), (.55, .14, '#6f8a93'), (.68, .11, '#45625c'), (.80, .07, '#2b443b')): e = fbm(1, 90, 5, 1, int(y * 100), 4, .55)[0]; F(im, [*zip(W * x, H * (y - a * e)), (W, H), (0, H)], c)
    put('hills', Image.fromarray(im))
def menus():
    B, M = 'Montserrat:bold', 'Montserrat:medium'
    plate('menu', 1.7, .46, '#f3ead2', [('THỰC ĐƠN HÔM NAY', B, .2, .2, '#b0392a', None), ('CƠM SUẤT   ·   RAU   ·   CANH   ·   THỊT KHO   ·   CÁ RÁN', M, .115, .52, '#3b332c', None), ('BÚN   ·   PHỞ   ·   MÌ XÀO', M, .115, .77, '#3b332c', None)], 1024); plate('menu2', 1.7, .46, '#2f6f4a', [('CĂNG TIN', B, .34, .4, '#ffffff', None), ('ĐỒ UỐNG   ·   BÁNH MÌ   ·   SỮA CHUA', M, .125, .76, '#e8f2ea', None)], 1024)
    plate('sign_can', 1.1, .36, '#1d2c50', [('CĂNG TIN · CANTEEN', B, .24, .3, '#ffffff', None), ('← LỚP HỌC       CẦU THANG →', M, .17, .70, '#d4dcec', None)], 640); plate('house2', .3, .42, '#f6f6f1', [('THÔNG BÁO', B, .07, .13, '#33424c', None), *[('— ' * 8, M, .035, .27 + i * .075, '#66757d', None) for i in range(8)]], 256, '#c9b27a')
def wallpaint(W=2048, H=1100):
    """students' painting on a cream wall, made up here in the manner and the colours of the one that was there: beams of coloured cells outlined in yellow, a lamp with leaves, wheels, bubbles, curls, thin red twigs. The wall shows round it"""
    s = 2; im = np.zeros((H * s, W * s, 4), np.uint8); r = np.random.default_rng(21); Q = lambda P: [np.round(np.array(P, float) * [W * s, H * s] * 16).astype(np.int32)]; C = lambda c: (*rgb(c), 255); K = W * s / 4.1                 # (K: pixels a metre)
    fill = lambda P, c: cv2.fillPoly(im, Q(P), C(c), cv2.LINE_AA, 4); line = lambda P, c, w, shut=False: cv2.polylines(im, Q(P), shut, C(c), max(1, int(w * K)), cv2.LINE_AA, 4); disc = lambda x, y, q, c, w=-1: cv2.circle(im, (int(x * W * s), int(y * H * s)), max(1, int(q * K)), C(c), w if w < 0 else max(1, int(w * K)), cv2.LINE_AA)
    TEAL, NAVY, RED, GOLD, MAUVE, ICE = ['#2f8f9a', '#4fb3b5', '#1f6f86'], ['#27457e', '#34609f', '#1d2f5c'], ['#b8383a', '#d9604a'], ['#e6b23a', '#f0cf62'], ['#7a5a9c', '#a386bd'], ['#bfe0df', '#e4efe6']
    def beam(P, w, n, pal):
        """a beam along P, w wide (metres), cut into cells"""
        A = np.array(P, float) * [4.1, 2.2]
        for a, b in zip(A, A[1:]):
            L = np.linalg.norm(b - a); t = (b - a) / L; u = np.array([-t[1], t[0]]); g = lambda q, k: tuple((a + t * q + u * k) / [4.1, 2.2]); e = w / 2; out = [g(-e, -e), g(L + e, -e), g(L + e, e), g(-e, e)]; line(out, '#e8c22e', .085, True); fill(out, '#1f2f52'); m = max(2, int(L * n)); cut = np.r_[-e, np.sort(r.uniform(0, L, m - 1)), L + e]
            for i, (c0, c1) in enumerate(zip(cut, cut[1:])):
                if c1 - c0 < .03: continue
                k = r.uniform(-.2, .2) * w; x = r.uniform(-.25, .25) * (c1 - c0); A_ = [g(c0 + .012, -e + .014), g(c1 - .012 + x * .3, -e + .014), g(c1 - .012, k - .008), g(c0 + .012, k - .008)]; B_ = [g(c0 + .012, k + .008), g(c1 - .012, k + .008), g(c1 - .012 - x * .3, e - .014), g(c0 + .012, e - .014)]
                for c in (A_, B_): fill(c, pal[int(r.integers(len(pal)))])
            line(out, '#22283e', .012, True)
    def wheel(x, y, q, c):
        for k, col in ((1, '#22283e'), (.90, c), (.62, '#f3ead0'), (.46, c), (.20, '#22283e')): disc(x, y, q * k, col)
    curl = lambda x, y, q, a, c, w=.022, n=1.6, m=1: line([(x + math.cos(a + m * t * n * 6.28) * q * (1 - t) / 4.1, y + math.sin(a + m * t * n * 6.28) * q * (1 - t) / 2.2) for t in np.linspace(0, .94, 70)], c, w)
    def twig(x, y, a, l, w, d=0):
        x1, y1 = x + math.cos(a) * l / 4.1, y + math.sin(a) * l / 2.2; line([(x, y), ((x + x1) / 2 + r.normal(0, .004), (y + y1) / 2 + r.normal(0, .006)), (x1, y1)], '#c8565a', w)
        if d < 4: [twig(x1, y1, a + b + r.normal(0, .15), l * r.uniform(.55, .8), w * .72, d + 1) for b in ((-.55, .5) if d % 2 else (-.4, .7))]
    twig(.955, .30, -2.35, .30, .016); twig(.955, .30, -1.75, .26, .014)
    for x, y, q, a, m in ((.045, .42, .17, .6, 1), (.115, .86, .13, 2.2, -1), (.40, .90, .12, 4.0, 1), (.66, .10, .12, 1.0, -1), (.055, .66, .10, 3.4, 1)): curl(x, y, q, a, '#a386bd', .020, 1.7, m)
    beam([(.10, .22), (.10, .70)], .15, 6, TEAL + NAVY); beam([(.02, .20), (.30, .20)], .14, 7, RED + GOLD + NAVY); beam([(.27, .20), (.27, .52), (.40, .52)], .13, 6, NAVY + TEAL); beam([(.60, .94), (.60, .26)], .16, 6, TEAL + NAVY + ICE); beam([(.60, .28), (.74, .28), (.74, .60)], .14, 6, NAVY + TEAL); beam([(.74, .58), (.92, .58), (.92, .40)], .14, 7, TEAL + ICE + NAVY); beam([(.78, .80), (.94, .80)], .12, 7, RED + GOLD)
    # the lamp in the middle, leaves for its light
    cx, cy = .455, .36
    for i in range(11): a = -math.pi * (.06 + .88 * i / 10); L_ = .40 + .07 * (i % 2); d = np.array([math.cos(a), math.sin(a)]); u = np.array([-d[1], d[0]]); t = np.linspace(0, 1, 16); f_ = np.sin(np.pi * t ** .8) * .052; c0 = np.array([cx * 4.1, cy * 2.2]) + d * .21; P = [*[tuple((c0 + d * L_ * a_ + u * b_) / [4.1, 2.2]) for a_, b_ in zip(t, f_)], *[tuple((c0 + d * L_ * a_ - u * b_) / [4.1, 2.2]) for a_, b_ in zip(t[::-1], f_[::-1])]]; fill(P, ['#4fb3b5', '#8fd0c8', '#2f8f9a'][i % 3]); line(P, '#1f6f86', .010, True); line([tuple(c0 / [4.1, 2.2]), tuple((c0 + d * L_ * .86) / [4.1, 2.2])], '#1f6f86', .008)
    e = np.linspace(0, 6.28, 50); fill([(cx + .205 * math.cos(a) / 4.1, cy + .215 * math.sin(a) / 2.2) for a in e], '#e8c22e'); fill([(cx + .18 * math.cos(a) / 4.1, cy + .19 * math.sin(a) / 2.2) for a in e], '#fbf3cf'); fill([(cx - .085 / 4.1, cy + .16 / 2.2), (cx + .085 / 4.1, cy + .16 / 2.2), (cx + .07 / 4.1, cy + .36 / 2.2), (cx - .07 / 4.1, cy + .36 / 2.2)], '#34609f'); [line([(cx - .085 / 4.1, cy + y / 2.2), (cx + .085 / 4.1, cy + (y + .02) / 2.2)], '#e8c22e', .016) for y in (.20, .255, .31)]
    line([(cx + (-.10 + .2 * t) / 4.1 + .022 * math.sin(t * 25.1) / 4.1, cy + (.02 - .055 * math.cos(t * 25.1)) / 2.2) for t in np.linspace(0, 1, 90)], '#d9604a', .012); [line([(cx + e_ * .10 / 4.1, cy + (.02 - .055) / 2.2), (cx + e_ * .05 / 4.1, cy + .17 / 2.2)], '#d9604a', .010) for e_ in (-1, 1)]; line([(cx, cy + .36 / 2.2), (cx - .01, cy + .62 / 2.2), (cx + .015, cy + .86 / 2.2), (cx - .005, .99)], '#22283e', .018)
    for x, y, q, c in ((.10, .20, .10, '#d9604a'), (.60, .22, .12, '#e6b23a'), (.92, .36, .085, '#d9604a'), (.27, .54, .075, '#e6b23a'), (.74, .60, .08, '#4fb3b5'), (.10, .74, .085, '#e6b23a')): wheel(x, y, q, c)
    for i in range(46): a = r.uniform(0, 6.28); q = abs(r.normal(0, .26)); x, y = .725 + q * math.cos(a) / 4.1, .83 + q * .62 * math.sin(a) / 2.2; k = r.uniform(.022, .068); c = ['#c23a4a', '#e6b23a', '#f0b6b0', '#f3ead0', '#d9604a', '#a386bd'][int(r.integers(6))]; y < .97 and [disc(x, y, k, '#5a3a4a' if i % 3 else '#b8383a'), disc(x, y, k * .84, c), i % 2 and disc(x, y, k * .42, '#f8efd8')]
    for x, y, k in ((.03, .90, .035), (.17, .93, .05), (.21, .80, .028), (.34, .75, .04), (.96, .95, .045), (.52, .82, .03)): disc(x, y, k, '#8fbccb', .010)
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA); a = im[..., :3].astype(np.float32) * (.93 + .14 * fbm(H, W, 40, 60, 5, 4)[..., None]); m = im[..., 3:4]; body = np.where(m > 8, a / np.maximum(m / 255., .04), 0); near = cv2.dilate(np.clip(body, 0, 255).astype(np.uint8), np.ones((5, 5), np.uint8)); body = np.where(m > 8, np.clip(body, 0, 255), near); puta('wallpaint', Image.fromarray(np.dstack([body.astype(np.uint8), im[..., 3]])), 90)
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
    im = Image.new('RGB', (360, 150), '#0d2b20'); d = ImageDraw.Draw(im); f = font(B, 104); bb = d.textbbox((0, 0), 'EXIT', font=f); d.text(((360 - bb[2] + bb[0]) / 2 - bb[0], 75 - (bb[1] + bb[3]) / 2), 'EXIT', font=f, fill='#dfeee4'); put('exit2', im, 90)
    # the building's list of floors by the stair; on the glass, read from the stair's side
    im = Image.new('RGBA', (560, 750), (255, 255, 255, 0)); d = ImageDraw.Draw(im); d.rectangle([4, 30, 548, 140], fill='#dc5a1e'); d.text((24, 58), 'DETECH', font=font(B, 46), fill='#ffffff'); d.text((236, 66), 'DANH MỤC CÁC TẦNG', font=font(M, 27), fill='#ffe9d8'); d.rectangle([250, 190, 548, 742], fill='#eef0f0')
    [(d.rectangle([44, 190 + i * 132, 232, 286 + i * 132], fill='#a9adb4'), d.rectangle([44, 200 + i * 132, 118, 276 + i * 132], fill='#dc5a1e'), d.text((66, 204 + i * 132), str(4 - i), font=font(B, 54), fill='#ffffff'), d.text((268, 204 + i * 132), t, font=font(B, 25), fill='#b8322c'), d.text((268, 242 + i * 132), u, font=font(M, 19), fill='#30343c')) for i, (t, u) in enumerate((('VĂN PHÒNG', 'các đơn vị trong toà nhà'), ('ĐẠI HỌC FPT', 'phòng máy · phòng học'), ('ĐẠI HỌC FPT', 'phòng học 202 – 227 · căng tin'), ('ĐẠI HỌC FPT', 'sảnh · tuyển sinh · phòng học')))]; puta('floors', im, 88)
    im = Image.new('RGBA', (512, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font('Montserrat:bold:italic', 52); w = d.textlength('FPT UNIVERSITY', font=f); x = (512 - w) / 2; d.text((x, 34), 'FPT', font=f, fill='#e8702a'); d.text((x + d.textlength('FPT ', font=f), 34), 'UNIVERSITY', font=f, fill='#1f3e92'); f = font(B, 36); t = 'TRƯỜNG ĐẠI HỌC FPT'; d.text(((512 - d.textlength(t, font=f)) / 2, 126), t, font=f, fill='#1f2f6e'); d.rectangle([20, 200, 492, 240], fill='#e2622a'); puta('glassname', im, 90)
    plate('nosmoking', .2, .3, '#5a7f92', [('KHÔNG', B, .1, .74, '#e8f0f4', None), ('HÚT THUỐC', B, .1, .87, '#e8f0f4', None)], 200); im = Image.open(base.TEX + '/nosmoking.webp'); d = ImageDraw.Draw(im); d.ellipse([40, 30, 160, 150], outline='#e8f0f4', width=12); d.rectangle([62, 84, 138, 98], fill='#e8f0f4'); d.line([(60, 50), (140, 130)], fill='#e8f0f4', width=11); put('nosmoking', im, 88)
    for n in ('101', '102', '202', '203', '205', '214', '103', '104', '105', '106', '107', '108', '109', '110', '111', '112', '113', '114', '125', '127', '204', '206', '208', '210', '212', '215', '217', '219', '221', '223', '225', '226', '227'):                          # an oval of orange red over each door, as one shows in his pictures of the hall
        im = Image.new('RGBA', (256, 176), (200, 72, 30, 0)); d = ImageDraw.Draw(im); d.ellipse([3, 3, 252, 172], fill=(200, 72, 30, 255), outline=(150, 48, 20, 255), width=4); f = font(B, 84); w = d.textlength(n, font=f); bb = d.textbbox((0, 0), n, font=f); d.text(((256 - w) / 2, 88 - (bb[1] + bb[3]) / 2), n, font=f, fill=(255, 244, 234, 255)); puta('no' + n, im, 90)
    # over the canteen: which way to the rooms, the great hall, out (28 February 2012); its fellow by the counter; what hangs across the flight that is not the school's
    R_ = [('Class Room / Phòng lý thuyết', '206–221   215–227', '↔'), ('Hall / Hội trường lớn', '202–204', '←'), ('Class Room / Phòng lý thuyết', '210–214', '→'), ('EXIT / Lối ra', '', '↑')]
    plate('sign_way', .74, .40, '#1c2547', [q for i, (t, n, a) in enumerate(R_) for q in ((t, B, .085, .10 + i * .25 if n else .14 + i * .25, '#e8ecf4', None), (n, M, .07, .195 + i * .25, '#cfd6e6', None), (a, 'DejaVuSans-Bold', .12, .13 + i * .25, '#ffffff', .885))], 640)
    plate('sign_it', .44, .12, '#1c2547', [('IT Support', B, .52, .5, '#e8ecf4', None)], 320); plate('sign_shut', .38, .2, '#e8e6de', [('TẦNG 3 · TẦNG 4', B, .24, .34, '#2f3440', None), ('đơn vị khác trong toà nhà', M, .15, .70, '#4a4f5a', None)], 384)
    plate('sign_up', .7, .4, '#2a3350', [('TẦNG 2', B, .2, .2, '#e8ecf4', None), ('← LỚP HỌC', M, .14, .48, '#d4dcec', None), ('CẦU THANG →', M, .14, .7, '#d4dcec', None)], 384)
    plate('house', .45, .7, '#f4f6f2', [('NỘI QUY', B, .06, .1, '#c8402c', None), *[('— ' * 9, M, .03, .2 + i * .062, '#5a6a72', None) for i in range(12)]], 320, '#8fa8a0')
def campus():
    """the ground of the campus model, drawn anew after its photograph seen from above: 1560 by 600, the wall's side up"""
    W, H = 1560, 600; im = (hexc('#2c8350') * (.90 + .2 * fbm(H, W, 40, 16, 3, 4, .6)[..., None])).clip(0, 255).astype(np.uint8).copy(); q = lambda pts: np.round(np.array(pts, float) * 16).astype(np.int32); C = lambda c: tuple(float(v) for v in rgb(c)); F = lambda pts, c: cv2.fillPoly(im, [q(pts)], C(c), cv2.LINE_AA, 4); L = lambda pts, c, w, shut=False: cv2.polylines(im, [q(pts)], shut, C(c), w, cv2.LINE_AA, 4)
    F([(0, 14), (420, 10), (1050, 14), (1240, 40), (1330, 140), (1345, 300), (1320, 430), (1230, 520), (960, 545), (780, 535), (650, 543), (560, 530), (420, 528), (330, 540), (280, 535), (240, 518), (0, 512)], '#47606c'); rd, pa = '#272f3b', '#2f3b47'
    for x in range(-150, 1240, 130): L([(x + 128, 318), (x + 235, 520)], pa, 6)
    for y in (368, 412, 456): L([(0, y), (1220, y)], '#3a4a56', 4)
    L([(0, 60), (12, 200), (14, 300)], pa, 14); L([(0, 512), (240, 518), (280, 535), (330, 540), (420, 528), (560, 530), (650, 543), (780, 535), (960, 545), (1230, 522), (1330, 430), (1350, 300), (1335, 140), (1245, 42), (1050, 16)], rd, 13); L([(470, 280), (560, 215), (650, 172)], pa, 9); L([(470, 280), (430, 180), (425, 20)], pa, 6); cv2.ellipse(im, (470, 285), (36, 26), 0, 0, 360, C(rd), -1, cv2.LINE_AA)
    F([(0, 288), (1345, 288), (1350, 319), (0, 319)], rd); [F([(x, 302), (x + 28, 302), (x + 28, 307), (x, 307)], '#e9ecec') for x in range(50, 1330, 110)]
    for pts in ([(790, 150), (850, 128), (905, 150), (912, 250), (885, 284), (800, 284), (770, 220)], [(1040, 175), (1120, 140), (1185, 165), (1195, 250), (1130, 282), (1050, 272)], [(1100, 500), (1190, 488), (1250, 500), (1215, 530), (1130, 536)], [(812, 440), (842, 410), (872, 432), (860, 452)]): F(pts, '#2f7ec6'); L(pts, '#5fa4dc', 2, True)
    for r in ((85, 75, 175, 205), (190, 62, 390, 138), (190, 140, 232, 194)): a, b, c, d = r; F([(a, b), (c, b), (c, d), (a, d)], '#58c583'); L([(a + 5, b + 5), (c - 5, b + 5), (c - 5, d - 5), (a + 5, d - 5)], '#245c3e', 2, True)
    L([(90, 140), (170, 140)], '#245c3e', 2); cv2.circle(im, (130, 140), 15, C('#245c3e'), 2, cv2.LINE_AA); L([(110, 80), (110, 97), (150, 97), (150, 80)], '#245c3e', 2); L([(110, 200), (110, 183), (150, 183), (150, 200)], '#245c3e', 2); L([(290, 67), (290, 133)], '#245c3e', 2); cv2.circle(im, (290, 100), 15, C('#245c3e'), 2, cv2.LINE_AA)
    for x, y in ((305, 16), (690, 14), (225, 580), (680, 584), (1470, 24), (1240, 574)): cv2.ellipse(im, (x, y), (58, 9), 0, 0, 360, C('#e06a34'), -1, cv2.LINE_AA); L([(x - 38, y), (x + 36, y)], '#7a2f14', 2)
    put('campus', Image.fromarray(im), 90); plate('leansign', .297, .21, '#eef1f6', [('XIN KHÔNG TỲ TAY', 'Montserrat:bold', .15, .24, '#23262e', None), ('LÊN MẶT KÍNH', 'Montserrat:bold', .15, .43, '#23262e', None), ('PLEASE DO NOT LEAN', 'Montserrat:medium', .10, .66, '#23262e', None), ('ON THE GLASS', 'Montserrat:medium', .10, .80, '#23262e', None)], 420, '#23262e')
def whiteboard(): a = np.full((512, 1024, 3), 1., np.float32) * hexc('#e9f0ee'); f = fbm(512, 1024, 4, 7, 21, 5, .6); save('whiteboard', a * (.955 + .07 * f[..., None]), 90)
def dial(S=256):
    im = Image.new('RGB', (S * 2, S * 2), '#f5f6f4'); d = ImageDraw.Draw(im); c = S
    for i in range(60): a = i * np.pi / 30; r0 = .84 if i % 5 else .76; d.line([(c + np.sin(a) * S * r0, c - np.cos(a) * S * r0), (c + np.sin(a) * S * .9, c - np.cos(a) * S * .9)], fill='#22262c', width=3 if i % 5 else 8)
    f = font('Montserrat:medium', 52); [d.text((c + np.sin(i * np.pi / 6) * S * .62 - d.textlength(str(i), font=f) / 2, c - np.cos(i * np.pi / 6) * S * .62 - 34), str(i), font=f, fill='#22262c') for i in range(1, 13)]; put('dial', im.resize((S, S), Image.LANCZOS), 90)
def vasepaint(W=2048, H=1024):
    """celadon; low round it a pond in cobalt (lotus leaves, reeds, ripples), pale green sprays above, a few strokes like writing at its shoulder: after the vase of 28 April 2009, the brushwork made up"""
    r = np.random.default_rng(5); f = fbm(H, W, 6, 10, 3, 5, .6); im = mix(hexc('#b3cfc5'), hexc('#cfe2d9'), f).astype(np.float32); L = np.zeros((H, W, 4), np.float32)
    def ink(pts, c, a, w=0):
        for dx in (-W, 0, W):
            q = np.round((np.array(pts, float) + [dx, 0]) * 16).astype(np.int32); m = np.zeros((H, W), np.uint8); cv2.polylines(m, [q], False, 255, w, cv2.LINE_AA, 4) if w else cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4)
            if m.any(): b = (m.astype(np.float32) / 255 * a)[..., None]; im[:] = im * (1 - b) + np.array(hexc(c), np.float32) * b
    for i in range(26): x = r.uniform(0, W); y = H * r.uniform(.70, .84); w = r.uniform(120, 300); ink([(x + w * t, y + 5 * np.sin(t * 14)) for t in np.linspace(0, 1, 24)], '#7d9fcf', .55, 4)
    for i in range(16): x, y = r.uniform(0, W), H * r.uniform(.34, .56); t0 = r.uniform(-.8, .8); [ink([(x + k * 16 * np.sin(t0) + np.cos(a) * 15 * e, y - k * 16 * np.cos(t0) + np.sin(a) * 9 * e) for a in np.linspace(0, 6.28, 14)], '#8dbb9c', .5) for k in range(7) for e in (1.,)]
    for i in range(44):                                                              # lotus leaves, seen from the side, their ribs
        x = W * (i + r.uniform(-.3, .3)) / 44; y = H * r.uniform(.64, .84); R_ = r.uniform(40, 92); c = ['#2b46a0', '#1f3486', '#4767b8'][i % 3]; e = np.linspace(0, 6.28, 30); ink([(x + np.cos(a) * R_ * (1 + .10 * np.sin(a * 5)), y + np.sin(a) * R_ * .46) for a in e], c, .85); [ink([(x, y), (x + np.cos(a) * R_ * .9, y + np.sin(a) * R_ * .42)], '#a9bfe2', .6, 2) for a in np.linspace(.3, 6.0, 7)]
    for i in range(74): x = r.uniform(0, W); y = H * .84; h_ = H * r.uniform(.16, .40); b = r.uniform(-90, 90); ink([(x + b * t ** 2, y - h_ * t) for t in np.linspace(0, 1, 14)], '#22398e', .85, 3); i % 3 == 0 and ink([(x + b + np.cos(a) * 8, y - h_ + np.sin(a) * 17) for a in np.linspace(0, 6.28, 12)], '#22398e', .9)
    for i in range(12): x, y = W * (.10 + i * .017), H * .17; [ink([(x + r.uniform(-9, 9), y + r.uniform(-14, 14)), (x + r.uniform(-9, 9), y + r.uniform(-14, 14))], '#2b3f86', .8, 3) for _ in range(4)]
    put('vasepaint', Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).resize((1024, 512), Image.LANCZOS), 90)
def leaves():
    """single leaves, each filling its own strip (its tip to the right): dieffenbachia, dracaena, zamioculcas, a palm's leaflet; petal of a lily"""
    W, H = 1024, 256; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W, (y / H - .5) * 2
    vein = np.exp(-(v / .035) ** 2); rib = .5 + .5 * np.cos((u * 26 - np.abs(v) * 7) * 2 * np.pi / 1.); f = fbm(H, W, 6, 20, 31, 5, .62)
    side = np.exp(-(np.abs(((u * 15 - np.abs(v) * 5.5) % 1) - .5) / .085) ** 2) * np.clip(np.abs(v) * 4, 0, 1); f2 = fbm(H, W, 40, 14, 37, 5, .6)      # (the ribs slant towards the tip)
    k = np.clip((.80 - np.abs(v) - .34 * (f2 - .5)) * 5, 0, 1); a = mix(hexc('#2c6e30'), mix(hexc('#7fb03a'), hexc('#b7d05c'), np.clip(1.15 - np.abs(v) * 1.1 + .5 * (f - .5), 0, 1)), k); a = mix(a, hexc('#dbe59a'), np.clip(vein * .8 + side * .22, 0, 1)); save('dieff', a * (.92 + .14 * f[..., None]), 88)
    k = np.clip((.40 - np.abs(v) - .40 * (f2 - .5) - .35 * u) * 3.2, 0, 1); a = mix(mix(hexc('#1f5a2c'), hexc('#2f7336'), f), hexc('#a5c860'), k); a = mix(a, hexc('#8fba62'), np.clip(vein * .7 + side * .20, 0, 1)); save('dieffb', a * (.92 + .14 * f[..., None]), 88); a = mix(hexc('#1f4a26'), hexc('#3c6f34'), np.clip(f + .15 * np.cos(v * 30), 0, 1)); a = mix(a, hexc('#7fa35a'), vein * .4); save('lilyleaf', a, 86)
    a = mix(hexc('#1f5226'), hexc('#3f7f36'), np.clip(f + .25 * np.cos(v * 40), 0, 1)); a = mix(a, hexc('#7fae5c'), vein * .5); save('dracaena', a, 88); a = mix(hexc('#23642a'), hexc('#4b9238'), np.clip(f * 1.1, 0, 1)); a = mix(a, hexc('#93c268'), vein * .45); save('zzleaf', a, 88); a = mix(hexc('#cfdc93'), hexc('#fffdf0'), np.clip(u * 1.9 - .12 + .1 * (f - .5), 0, 1)); a = mix(a, hexc('#c9d898'), vein * .5 * np.clip(1 - u, 0, 1)); save('petal', a, 90)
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
def cleaning():
    """what the desk of 28 February 2012 shows: the label of the can of air, those of the two bottles, the laptop's desktop. The layout is as in his pictures, names and drawings are made up"""
    W, H = 768, 384; im = Image.new('RGB', (W, H), '#eef0ee'); d = ImageDraw.Draw(im); d.rectangle([0, 150, 470, H - 34], fill='#24398a'); d.polygon([(0, 60), (470, 30), (470, 128), (0, 165)], fill='#e8622a'); d.rectangle([0, 0, 470, 26], fill='#dfe6ea'); d.rectangle([0, H - 34, W, H], fill='#e8622a'); f = font('Montserrat:bold:italic', 50)
    d.text((34, 60), 'XỊT BỤI', font=f, fill='#ffffff'); d.text((262, 74), 'KHÍ NÉN', font=font('Montserrat:bold', 30), fill='#f2c61e'); d.text((60, 312), 'cho máy tính, máy ảnh', font=font('Montserrat:medium', 22), fill='#e9eefc')
    for a in range(3):
        for b in range(2): x, y = 120 + a * 92, 196 + b * 74; d.ellipse([x - 31, y - 31, x + 31, y + 31], fill='#f4f6fa'); d.rounded_rectangle([x - 17, y - 11 + 3 * a, x + 17, y + 13], 4, fill='#24398a'); d.ellipse([x - 7, y - 4, x + 7, y + 10], fill='#f4f6fa')
    r = np.random.default_rng(3); [d.rectangle([500, 22 + j * 9, 500 + int(r.uniform(120, 236)), 24 + j * 9], fill='#8d949c') for j in range(34) if j % 9 != 8]; [d.rectangle([500 + 3 * j, 338, 500 + 3 * j + int(r.integers(1, 3)), 346], fill='#20242c') for j in range(40)]; put('canlabel', im, 86)
    im = Image.new('RGB', (512, 256), '#27408c'); d = ImageDraw.Draw(im); d.rectangle([256, 0, 512, 118], fill='#a9cc3a'); d.rectangle([256, 118, 512, 148], fill='#f4f4ee'); d.rectangle([256, 148, 512, 256], fill='#ee8a2c')
    for x, c in ((20, '#dfe8fa'), (276, '#ffffff')): d.text((x, 24), 'LAU', font=font('Montserrat:bold', 46), fill=c); d.text((x, 74), 'MÀN HÌNH', font=font('Montserrat:bold', 34), fill=c); [d.rectangle([x, 160 + j * 14, x + int(r.uniform(120, 208)), 163 + j * 14], fill=c) for j in range(6)]
    put('lcdlabel', im, 86)
    W, H = 768, 492; y, x = np.mgrid[0:H, 0:W].astype(np.float32); a = mix(hexc('#0b1640'), hexc('#2a5cc0'), np.clip(1.1 - np.hypot(x - 560, y - 520) / 620, 0, 1)); im = Image.fromarray(a.astype(np.uint8)).resize((W * 2, H * 2)); d = ImageDraw.Draw(im)
    for i, (q, c, w) in enumerate(((760, '#d8602a', 34), (690, '#f3ead8', 20), (620, '#7a3a2a', 10), (540, '#c8d8f2', 12), (470, '#e08a3a', 24))): d.arc([1240 - q, 1080 - q, 1240 + q, 1080 + q], 180, 300, fill=c, width=w)
    for i in range(13): t = math.radians(182 + i * 9); d.line([(1240 + 470 * math.cos(t), 1080 + 470 * math.sin(t)), (1240 + 770 * math.cos(t), 1080 + 770 * math.sin(t))], fill='#10204e', width=7)
    im = im.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); C = ['#e9c54a', '#dfe8f4', '#5fa8e0', '#e8713a', '#7cc06a', '#c9d4e2']
    for a in range(5):
        for b in range(7):
            if a > 2 and b > 4 - (a - 3): continue
            X, Y = 26 + a * 52, 18 + b * 62; d.rounded_rectangle([X, Y, X + 26, Y + 24], 4, fill=C[int(r.integers(6))]); d.rectangle([X - 5, Y + 31, X + 31, Y + 33], fill='#dfe6f2')
    d.rectangle([0, H - 26, W, H], fill='#101a34'); d.ellipse([6, H - 24, 28, H - 2], fill='#4f9ae0'); [d.rounded_rectangle([44 + 34 * j, H - 22, 68 + 34 * j, H - 4], 3, fill=c) for j, c in enumerate(('#e9c54a', '#e8713a', '#5fa8e0', '#dfe8f4'))]; put('deskpic', im, 88)
def back(S=512):
    """what the walls round the yard behind, its ground and the neighbour's tin roof wear (view.js: BACK), near white, coloured by the page at each hour: washed plaster with the rain's runs down it, 4 m; concrete with old puddles, 5 m; eight ridges, 1.44 m"""
    f = lambda a, b, s, o=4: np.clip((fbm(S, S, a, b, s, o) - .5) * 3.2, -1, 1); run = np.clip(f(2, 34, 31, 3) + .2, 0, 1) * np.clip(f(2, 7, 32) + .25, 0, 1)
    w = 234 * (1 + .035 * f(4, 4, 33) + .02 * f(60, 60, 34, 2) - .08 * run - .05 * np.clip(f(2, 3, 35), 0, 1)); save('ngoai-vach', np.stack([w, w * (1 - .02 * run), w * (.985 - .05 * run)], -1), 82)
    c = f(4, 4, 36); c = 226 * (1 + .09 * c + .06 * f(22, 22, 37) + .06 * f(80, 80, 38, 2) - .14 * np.exp(-((f(3, 3, 39) - .1) / .05) ** 2)); save('ngoai-san', np.clip(np.stack([c, c, c * .985], -1), 0, 255), 82)
    y = np.arange(S // 2)[:, None] / (S // 2) * 8 * 2 * np.pi; g = lambda a, b, s, o=4: np.clip((fbm(S // 2, S // 2, a, b, s, o) - .5) * 3.2, -1, 1); t = 222 * (1 + .16 * np.sin(y) + .09 * g(4, 3, 41) + .05 * g(24, 6, 42, 3)); save('ngoai-ton', np.clip(np.stack([t] * 3, -1), 0, 255), 80)
ALL = dict(back=back, cleaning=cleaning, campus=campus, herring=herring, floors=lambda: (squares('redtile', 1.2, '#613528', '#7a4535', '#92705d', 11), squares('greytile', 1.2, '#7f7b73', '#95918a', '#b4b0a6', 12, tone=.035), squares('paletile', .6, '#d9ccc0', '#e6dbd0', '#b3a79b', 15, S=512, tone=.03), squares('darktile', .8, '#74767a', '#888a8c', '#a5a5a0', 13, tone=.04)), diagonal=diagonal, checker=checker, ceiling=ceiling, granite=granite2, louvre=louvre, blinds=blinds, frost=frost, welcome=welcome, boards=lambda: (board('board1', 1), board('board2', 2, kinds=(.2, .65, .15)), board('board3', 3, 9, 2, w=1.8, h=.9, px=1100, empty=.3, kinds=(.3, .1, .6))), posters=lambda: [poster(f'poster{i}', i, *q) for i, q in enumerate(((.5, .7), (.7, .5), (.3, .9), (.5, .5), (.6, .8)))], prints=prints, menus=menus, wallpaint=wallpaint, banner=banner, screens=screens, signs=signs, whiteboard=whiteboard, dial=dial, vase=vasepaint, leaves=leaves, pebbles=pebbles, woods=lambda: (cabinets(), basket(), tex.woods()), paint=tex.paint, cloths=tex.cloths)
if __name__ == '__main__':
    for n in (sys.argv[1:] or ALL): ALL[n](); print(n, end=' ', flush=True)
    print()
