"""What the home at the third staircase wears (his pictures of 2008-2010): the floor's 30 cm tiles, the wall unit's burr veneer, the bamboo mat, newspapers on the floor, prints. Nothing here is cut from a picture: all drawn."""
import numpy as np, cv2, os
from tex import *
from PIL import Image, ImageDraw, ImageFont
hx = lambda s: tuple(int(s.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif' + ('-Bold' if b else '') + '.ttf', s)
def floral(name, bg, leaves, flowers, n, S=768, sz=(60, 120), seed=1, q=84):
    g = np.random.default_rng(seed); im = np.zeros((S * 3, S * 3, 3), np.uint8); im[:] = hx(bg); at = [(d, e) for d in (0, S, 2 * S) for e in (0, S, 2 * S)]
    for _ in range(n):
        x, y = g.uniform(0, S, 2); L = g.uniform(*sz) * .7; an = g.uniform(0, 360); c = hx(leaves[g.integers(len(leaves))]); [cv2.ellipse(im, (int(x + a), int(y + b)), (int(L / 2), int(L * .17)), an, 0, 360, c, -1, cv2.LINE_AA) for a, b in at]
    for _ in range(n // 3):
        x, y = g.uniform(0, S, 2); r = g.uniform(*sz) * .45; c = np.array(hx(flowers[g.integers(len(flowers))]), float)
        for a, b in at:
            for ring, k in ((1., .82), (.72, 1.), (.42, 1.14)):
                for i in range(7): t = i * .8976 + ring * 3; cv2.circle(im, (int(x + a + r * .6 * ring * np.cos(t)), int(y + b + r * .6 * ring * np.sin(t))), max(2, int(r * .36 * (.5 + .5 * ring))), tuple(int(min(255, v * k)) for v in c), -1, cv2.LINE_AA)
            cv2.circle(im, (int(x + a), int(y + b)), max(2, int(r * .16)), hx('#e8c65a'), -1, cv2.LINE_AA)
    im = im[S:2 * S, S:2 * S].astype(np.float32); save(name, im * (.94 + .1 * fbm(S, S, 40, 40, seed + 3, 3)[..., None]), q)
def floor():
    S = 1024; k, e, r, u, v = tiles(S, S, 4, 4, 5, 11); f = fbm(S, S, 14, 14, 12, 5, .6); g = noise(S, S, 330, 330, 13); c = mix(hexc('#c9b3a3'), hexc('#dccbbd'), np.clip(f * .8 + (r[..., 0] - .5) * .3 + (g - .5) * .35, 0, 1)); c = mix(hexc('#7d6f66'), c, np.clip(e / 1.3, 0, 1)); save('h3tile', c, 90); save('h3tile_n', normal(np.clip(e, 0, 4) * .8, .5), 86)
def burr():
    S = 1024; a = fbm(S, S, 7, 7, 21, 6, .62); b = fbm(S, S, 16, 16, 22, 5, .6); w = warp(noise(S, S, 5, 190, 23), (a - .5) * 210, (b - .5) * 40); m = np.clip(.50 * a + .28 * b + .30 * w - .04, 0, 1); c = mix(hexc('#7a431a'), hexc('#b46c2e'), np.clip(m * 2, 0, 1)); c = mix(c, hexc('#d8964a'), np.clip(m * 2 - 1, 0, 1)); sp = noise(S, S, 120, 120, 25); c *= (1 - .35 * np.clip((sp - .82) * 6, 0, 1))[..., None]; save('h3burr', c, 90)
    save('h3door', wood(1024, 1024, '#b0662c', '#8c4b1c', '#cc8440', 27, (1.0, 1.0), 14, .35, .5, .3), 90)          # the straight-grained doors
def mat():
    S = 1024; y, x = np.mgrid[0:S, 0:S].astype(np.float32); n = 128; i = np.floor(x / S * n).astype(int); u = (x / S * n) % 1; r = np.random.default_rng(31).random(n); f = noise(S, S, 9, 256, 32); c = mix(hexc('#a89a5a'), hexc('#d8cb8e'), np.clip(.25 + .5 * r[i % n] + .35 * (f - .5), 0, 1)); c *= (.55 + .45 * np.clip(np.sin(u * np.pi) * 2.2, 0, 1))[..., None]
    for q in range(8):
        for d in (0, 13): yy = int((q + .5) * S / 8 + d); s = ((np.arange(S) // 5) % 2 == 0); c[yy:yy + 3, s] = c[yy:yy + 3, s] * .25 + hexc('#4a4426') * .75
    save('h3mat', c, 88); save('h3mat_n', normal(np.clip(np.sin(u * np.pi) * 3, 0, 1.6) * 2, .6), 84)
def news():
    """two spreads of a newspaper: columns of grey, headlines, dark pictures: nothing in it can be read"""
    W, H = 1024, 768; g = np.random.default_rng(41); im = np.full((H * 2, W, 3), hx('#d9d8d2'), np.uint8)
    for s in range(2):
        for p in range(2):
            x0, y0 = 26 + p * W // 2, 24 + s * H; pw = W // 2 - 52; y = y0
            while y < y0 + H - 90:
                kind = g.random(); h = int(g.uniform(90, 230)); h = min(h, y0 + H - 60 - y)
                if kind < .30: cv2.rectangle(im, (x0, y), (x0 + pw, y + h - 14), tuple(int(v) for v in g.uniform(120, 175, 1).repeat(3)), -1); [cv2.ellipse(im, (int(g.uniform(x0 + 30, x0 + pw - 30)), int(g.uniform(y + 20, y + h - 30))), (int(g.uniform(12, 50)), int(g.uniform(10, 30))), g.uniform(0, 90), 0, 360, tuple(int(v) for v in g.uniform(110, 205, 1).repeat(3)), -1, cv2.LINE_AA) for _ in range(7)]
                else:
                    hh = int(g.uniform(9, 22)); x = x0
                    while x < x0 + pw * g.uniform(.55, .98): w = int(g.uniform(.4, 1.5) * hh * 1.6); cv2.rectangle(im, (x, y), (min(x + w, x0 + pw), y + hh), hx('#4a4a4e') if kind < .8 else hx('#8a4a48'), -1); x += w + int(hh * .35)
                    n = int(g.integers(2, 4)); cw = pw // n
                    for c in range(n):
                        for yy in range(y + hh + 12, y + h - 12, 6): cv2.line(im, (x0 + c * cw, yy), (x0 + c * cw + int((cw - 12) * (1 if g.random() < .85 else g.uniform(.3, .8))), yy), hx('#9a9a9b'), 2)
                y += h
    save('h3news', im.astype(np.float32) * (.95 + .07 * fbm(H * 2, W, 8, 6, 43, 4)[..., None]), 82)
def plaid():
    S = 768; c = np.zeros((S, S, 3), np.float32); c[:] = hexc('#e6d3ae'); add = lambda a, w, col, k: [c.__setitem__((slice(a, a + w), slice(None)), c[a:a + w] * (1 - k) + hexc(col) * k), c.__setitem__((slice(None), slice(a, a + w)), c[:, a:a + w] * (1 - k) + hexc(col) * k)]
    add(40, 190, '#e08b4c', .55); add(430, 150, '#eef0e6', .55); [add(q, 9, '#9a8f62', .6) for q in (268, 290, 312, 620, 642)]; [add(q, 5, '#d8584a', .6) for q in (372, 390, 700)]; [add(q, 6, '#f4f2e6', .7) for q in (14, 246, 740)]; save('h3plaid', c * (.94 + .1 * noise(S, S, 256, 256, 51)[..., None]), 88)
def painting():
    """the picture on the west wall: a yellow house with white window frames under blue trees, people passing by"""
    S = 512; g = np.random.default_rng(61); im = np.zeros((S, S, 3), np.uint8); im[:] = hx('#d9d2b0')
    dab = lambda n, box, cs, r: [cv2.ellipse(im, (int(g.uniform(box[0], box[2])), int(g.uniform(box[1], box[3]))), (int(g.uniform(*r)), int(g.uniform(*r) * .45)), g.uniform(0, 180), 0, 360, tuple(int(np.clip(v + g.normal(0, 9), 0, 255)) for v in hx(cs[g.integers(len(cs))])), -1, cv2.LINE_AA) for _ in range(n)]
    dab(500, (0, 0, S, 210), ['#e9e3c4', '#cfd6cf', '#f0e6b8'], (8, 24)); dab(420, (0, 150, 330, 380), ['#d9a93a', '#e2b64e', '#c98f2c', '#efcf78'], (8, 22)); [(cv2.rectangle(im, (x, 190), (x + 34, 290), hx('#6e8f9a'), -1), cv2.rectangle(im, (x, 190), (x + 34, 290), hx('#f2efe2'), 5)) for x in (30, 100, 170, 240)]; cv2.rectangle(im, (0, 140), (330, 156), hx('#f0ead2'), -1); dab(260, (0, 380, S, S), ['#c9b48a', '#b89a6c', '#d9c8a0', '#8f8270'], (10, 30)); dab(700, (250, 20, S, 300), ['#3f7fc0', '#5fa0d8', '#8fc4e8', '#2f5f9a', '#a9d0d8'], (5, 16)); cv2.line(im, (400, 420), (392, 150), hx('#5a4a3c'), 12, cv2.LINE_AA)
    for x, y, c in ((90, 400, '#b8402f'), (130, 408, '#3a4a6a'), (210, 396, '#e8e2d2'), (300, 410, '#8a3a4a'), (330, 412, '#d8b04a')): cv2.ellipse(im, (x, y), (9, 26), 0, 0, 360, hx(c), -1, cv2.LINE_AA); cv2.circle(im, (x, y - 32), 7, hx('#8a6a50'), -1, cv2.LINE_AA)
    save('h3paint', im, 88); im[:] = hx('#5a86b8'); dab(500, (0, 0, S, 240), ['#6f9fd0', '#a9c8e0', '#e8e6dc', '#4f78b0'], (14, 40)); dab(300, (0, 230, S, 330), ['#4a5a4a', '#3a4a3c', '#6a7a5a'], (10, 26)); dab(500, (0, 320, S, S), ['#7fa0b8', '#c9a86a', '#5a7a94', '#d8c89a'], (12, 36)); save('h3paint2', im, 86)
def papers_():
    W, H = 640, 460; im = Image.new('RGB', (W, H), hx('#f3ecd2')); d = ImageDraw.Draw(im); d.rectangle((14, 14, W - 15, H - 15), outline=hx('#c08a3a'), width=8); d.rectangle((28, 28, W - 29, H - 29), outline=hx('#d8b46a'), width=2); d.ellipse((W / 2 - 26, 40, W / 2 + 26, 92), fill=hx('#c8322c')); d.polygon([(W / 2 + 14 * np.cos(np.radians(-90 + i * 144)), 66 + 14 * np.sin(np.radians(-90 + i * 144))) for i in range(5)], fill=hx('#f0c840')); d.text((W / 2, 160), 'GIẤY KHEN', font=F(46, True), fill=hx('#b82a26'), anchor='mm'); g = np.random.default_rng(71)
    for i, y in enumerate(range(210, 360, 26)): w = g.uniform(160, 420); d.line((W / 2 - w / 2, y, W / 2 + w / 2, y), fill=hx('#5a5a60'), width=4)
    d.ellipse((430, 350, 520, 440), outline=hx('#c8423a'), width=5); d.line((420, 410, 560, 380), fill=hx('#3a4a9a'), width=4); save('h3cert', np.array(im), 86)
    W, H = 420, 700; y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = mix(hexc('#2a3f9a'), hexc('#7fa8d8'), np.clip(y / H * 1.3, 0, 1)); c = mix(c, hexc('#8fbf6a'), np.clip((y / H - .45) * 1.4, 0, .6)); im = Image.fromarray(c.astype(np.uint8)); d = ImageDraw.Draw(im); [d.ellipse((a - r, b - r, a + r, b + r), fill=hx('#f4f2e0')) for a, b, r in zip(g.uniform(10, W - 10, 60), g.uniform(60, 420, 60), g.uniform(1, 4, 60))]; d.text((W / 2, 40), 'Chúc mừng năm mới', font=F(27, True), fill=hx('#f0d25a'), anchor='mm')
    for a, b, r, q in ((210, 280, 46, '#e8a0b8'), (150, 330, 34, '#f0c8d0'), (275, 335, 36, '#d8708c')): [d.ellipse((a + r * .7 * np.cos(i * 1.047) - r * .5, b + r * .7 * np.sin(i * 1.047) - r * .5, a + r * .7 * np.cos(i * 1.047) + r * .5, b + r * .7 * np.sin(i * 1.047) + r * .5), fill=hx(q)) for i in range(6)]; d.ellipse((a - r * .3, b - r * .3, a + r * .3, b + r * .3), fill=hx('#f0d25a'))
    for m in range(6):
        ox, oy = 26 + (m % 3) * 128, 470 + (m // 3) * 112; d.rectangle((ox, oy, ox + 112, oy + 100), fill=hx('#f4f2ea')); [d.rectangle((ox + 6 + (i % 7) * 15, oy + 18 + (i // 7) * 16, ox + 13 + (i % 7) * 15, oy + 26 + (i // 7) * 16), fill=hx('#b83a30' if i % 7 == 6 else '#4a4a55')) for i in range(31)]
    save('h3cal', np.array(im), 86)
def cake():
    S = 640; im = Image.new('RGB', (S, S), hx('#2a130c')); d = ImageDraw.Draw(im); g = np.random.default_rng(81)
    for i in range(46): t = i / 46 * 6.283; a, b = S / 2 + 292 * np.cos(t), S / 2 + 292 * np.sin(t); d.ellipse((a - 25, b - 25, a + 25, b + 25), fill=hx('#a5694a')); d.arc((a - 18, b - 18, a + 18, b + 18), 20, 220, fill=hx('#c98a66'), width=5)
    for a, b, r, c in ((210, 170, 52, '#f2efd8'), (300, 140, 56, '#e6eda0'), (396, 166, 54, '#f4f0f0'), (262, 232, 50, '#dfe88a'), (352, 238, 52, '#f0dfe6'), (440, 236, 44, '#eef0c0'), (160, 236, 40, '#4a2414'), (486, 182, 38, '#4a2414')):
        for k, q in ((1., .84), (.72, .94), (.44, 1.04)): [d.ellipse((a + r * .55 * k * np.cos(j * 1.047 + k * 5) - r * .45 * k, b + r * .55 * k * np.sin(j * 1.047 + k * 5) - r * .45 * k, a + r * .55 * k * np.cos(j * 1.047 + k * 5) + r * .45 * k, b + r * .55 * k * np.sin(j * 1.047 + k * 5) + r * .45 * k), fill=tuple(int(min(255, v * q)) for v in hx(c))) for j in range(6)]
    [d.ellipse((a - 15, b - 15, a + 15, b + 15), fill=hx('#b8141c')) for a, b in ((180, 292), (470, 300), (326, 84))]; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 45); d.text((S / 2, 392), 'Chúc mừng', font=f, fill=hx('#efe3b0'), anchor='mm'); d.text((S / 2, 462), 'sinh nhật', font=f, fill=hx('#efe3b0'), anchor='mm'); save('h3cake', np.array(im), 88)
def toys():
    W, H = 640, 420; im = Image.new('RGB', (W, H), hx('#1f4f9c')); d = ImageDraw.Draw(im); g = np.random.default_rng(91); [d.ellipse((a - r, b - r, a + r, b + r), outline=hx('#8fc4e8'), width=3) for a, b, r in zip(g.uniform(0, W, 40), g.uniform(0, H, 40), g.uniform(4, 18, 40))]
    for a, b, r, c in ((150, 180, 62, '#e8862c'), (330, 130, 50, '#d8322c'), (470, 220, 66, '#3a9a4a'), (270, 300, 54, '#e8c23a'), (530, 90, 40, '#c84a8a')): d.ellipse((a - r, b - r * .62, a + r, b + r * .62), fill=hx(c)); d.polygon([(a + r * .8, b), (a + r * 1.5, b - r * .5), (a + r * 1.5, b + r * .5)], fill=hx(c)); d.ellipse((a - r * .6, b - r * .28, a - r * .3, b + r * .02), fill=(250, 250, 250)); d.ellipse((a - r * .5, b - r * .2, a - r * .38, b - r * .06), fill=(10, 10, 10))
    save('h3toy', np.array(im), 84)
    S = 384; y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    for n, a, b, c in (('h3snack1', '#2f9a2a', '#9ad83a', '#f0d23a'), ('h3snack2', '#e8641c', '#f8c23a', '#f4ead0'), ('h3snack3', '#cfe4f2', '#ffffff', '#e0482c')):
        r = np.hypot(x - S * .5, y - S * .55); t = np.arctan2(y - S * .55, x - S * .5); im = mix(hexc(a), hexc(b), np.clip(.5 + .5 * np.sin(t * 6 + r * .03), 0, 1)); im = mix(im, hexc(c), np.clip((92 - r) / 4, 0, 1)); im = mix(im, hexc(a), np.clip(1 - np.abs(r - 62) / 9, 0, 1)); save(n, im * (.86 + .28 * fbm(S, S, 9, 9, 93, 4))[..., None], 82)
def frosted():
    S = 512; im = Image.new('RGB', (S // 2, S), hx('#b9c2b6')); d = ImageDraw.Draw(im); w = S // 2
    for q in (0, 1):
        y0 = 60 + q * 230
        for s in (1, -1): d.arc((w / 2 - 4 - (70 if s > 0 else 0), y0, w / 2 + 4 + (0 if s > 0 else 70), y0 + 92), 0, 300, fill=hx('#efe6c4'), width=11); d.arc((w / 2 - 44, y0 + 90 + (0 if s > 0 else 26), w / 2 + 44, y0 + 160 + (0 if s > 0 else 26)), 180 if s > 0 else 0, 360 if s > 0 else 180, fill=hx('#efe6c4'), width=9)
    d.line((w / 2, 20, w / 2, S - 20), fill=hx('#efe6c4'), width=8); save('h3frost', np.array(im).astype(np.float32) * (.94 + .1 * noise(S, w, 200, 100, 95)[..., None]), 86)
if __name__ == '__main__':
    floor(); burr(); mat(); news(); plaid(); painting(); papers_(); cake(); toys(); frosted(); floral('h3redfl', '#b81f2c', ['#3f7a4a', '#2f6a5a', '#7a9a4a'], ['#f0dfe0', '#e8b8c4', '#e8c23a', '#4a78c0', '#f4f0e8'], 70, seed=5); floral('h3pillow', '#f0ead8', ['#4f9a5a', '#2f7a6a', '#8fb84a'], ['#e2523a', '#f0b83a', '#e87aa0', '#5a8ad0'], 60, sz=(90, 170), seed=6)
    import glob; fs = sorted(glob.glob(OUT + '/h3*.webp')); print(len(fs), 'pictures', round(sum(os.path.getsize(f) for f in fs) / 1e3), 'KB'); T = []
    for f in fs: a = cv2.imread(f)[:, :, :3]; T.append(cv2.putText(cv2.resize(a, (300, 300)), os.path.basename(f), (4, 16), 0, .5, (0, 0, 255), 1))
    while len(T) % 8: T.append(np.zeros_like(T[0]))
    cv2.imwrite('/home/claude/ways/h3tex.jpg', np.vstack([np.hstack(T[i:i + 8]) for i in range(0, len(T), 8)]))
