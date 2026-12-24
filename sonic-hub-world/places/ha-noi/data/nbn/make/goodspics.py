"""what shops hold, drawn: python3 goodspics.py"""
from pics import *; import colorsys
F = lambda n, s: ImageFont.truetype(G + 'ofl/anton/' + n, s)
HU = [(.99, 1.015, .25), (.05, .09, .15), (.11, .15, .20), (.27, .36, .13), (.55, .63, .17), (.92, .95, .04), (.06, .10, .06)]
def col(r, s=(.45, .9), v=(.55, .98), h=None):
    q = HU[r.choice(len(HU), p=np.array([a[2] for a in HU]) / sum(a[2] for a in HU))]; return tuple(int(c * 255) for c in colorsys.hsv_to_rgb((r.uniform(q[0], q[1]) if h is None else h) % 1, r.uniform(*s) * .92, r.uniform(*v)))
def shade(im, k): return Image.fromarray(np.clip(np.asarray(im, np.float32) * k, 0, 255).astype(np.uint8))
def shelf():                                     # five shelves of packets, jars, tins and bottles; 2 m x 2 m
    S = 2048; r = np.random.default_rng(11); im = Image.new('RGB', (S, S), '#2c2823'); d = ImageDraw.Draw(im); f = F('Anton-Regular.ttf', 44); n = 5; h = S // n; W = ['KẸO', 'BÁNH', 'TRÀ', 'MỨT', 'SỮA', 'MÌ', 'CÀ PHÊ', 'BỘT', 'XÀ PHÒNG', 'NƯỚC']
    for j in range(n):
        y1 = (j + 1) * h - 26; x = 6; d.rectangle([0, j * h, S, y1], fill='#3a342d'); d.rectangle([0, j * h, S, j * h + 60], fill='#1d1a17')
        while x < S - 50:
            w = int(r.uniform(70, 190)); hh = int(h * r.uniform(.45, .80)); k = r.choice(4, p=[.42, .22, .2, .16]); rep = int(r.integers(1, 4)); c = col(r); c2 = col(r, (.0, .5), (.85, 1.)); word = W[r.integers(len(W))]
            for _ in range(rep):
                if x + w > S - 4: break
                if k == 0: d.rectangle([x, y1 - hh, x + w, y1], fill=c); d.rectangle([x, y1 - int(hh * .72), x + w, y1 - int(hh * .38)], fill=c2); d.rectangle([x + w - 9, y1 - hh, x + w, y1], fill=tuple(int(q * .6) for q in c)); t = f.getlength(word); q = F('Anton-Regular.ttf', max(12, int(44 * min(1.2, (w - 16) / t)))); d.text((x + w / 2, y1 - hh * .55), word, font=q, fill=c, anchor='mm')
                elif k == 1: a = w * .8; d.rounded_rectangle([x, y1 - hh * .8, x + a, y1], 16, fill=c); d.rectangle([x + 4, y1 - hh * .9, x + a - 4, y1 - hh * .78], fill=c2); d.rectangle([x, y1 - hh * .55, x + a, y1 - hh * .2], fill=c2); d.rectangle([x + a * .16, y1 - hh * .78, x + a * .24, y1 - 6], fill=tuple(min(255, int(q * 1.35)) for q in c))
                elif k == 2: a = w * .45; d.rounded_rectangle([x, y1 - hh * .72, x + a, y1], 12, fill=c); d.rectangle([x + a * .33, y1 - hh * .95, x + a * .67, y1 - hh * .70], fill=c); d.rectangle([x + a * .3, y1 - hh, x + a * .7, y1 - hh * .92], fill=c2); d.rectangle([x, y1 - hh * .5, x + a, y1 - hh * .2], fill=c2)
                else: a = w * .75; d.ellipse([x, y1 - hh * .62, x + a, y1 - hh * .46], fill=c2); d.rectangle([x, y1 - hh * .54, x + a, y1], fill=c); d.rectangle([x, y1 - hh * .40, x + a, y1 - hh * .16], fill=c2)
                x += int((w if k == 0 else w * .8 if k == 1 else w * .47 if k == 2 else w * .77) + r.uniform(2, 8))
            x += int(r.uniform(4, 22))
        d.rectangle([0, y1, S, (j + 1) * h], fill='#b9ad98'); d.rectangle([0, (j + 1) * h - 7, S, (j + 1) * h], fill='#6e6455')
    a = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32); y = np.mgrid[0:1024, 0:1024][0] / 1024 * n % 1; a *= (.62 + .42 * np.clip(y * 1.6, 0, 1))[..., None]; save('shelf', a + grain(1024, 1024, 2, 3)[..., None], 80)
def packs():                                     # packets hung in strings, one over another; 1.2 m x 1.2 m
    S = 2048; r = np.random.default_rng(5); im = Image.new('RGB', (S, S), '#2a2420'); W = ['BIM BIM', 'SNACK', 'KẸO', 'BÒ KHÔ', 'NGÔ CAY', 'KHOAI', 'Ô MAI', 'KẸO DẺO', 'BÁNH', 'QUE CAY']; q = [(x, y) for y in np.arange(-100, S, 215) for x in np.arange(-60, S, 165)]
    for i in r.permutation(len(q)):
        x, y = q[i] + r.uniform(-40, 40, 2); w, h = int(r.uniform(150, 215)), int(r.uniform(215, 310)); b = Image.new('RGBA', (w + 20, h + 20)); d = ImageDraw.Draw(b); c = col(r, (.6, .95), (.6, .98)); c2 = col(r, (.1, .7), (.8, 1.)); d.rounded_rectangle([10, 10, 10 + w, 10 + h], 10, fill=(*c, 255)); d.rectangle([10, 10, 10 + w, 34], fill=tuple(int(v * .8) for v in c)); d.rectangle([10, h - 14, 10 + w, h + 10], fill=tuple(int(v * .8) for v in c)); d.ellipse([w * .16, h * .44, w * .92, h * .88], fill=c2)
        for _ in range(5): u, v = r.uniform(.3, .75) * w, r.uniform(.52, .78) * h; s = r.uniform(10, 26); d.ellipse([u - s, v - s * .7, u + s, v + s * .7], fill=col(r, (.5, .9), (.5, .95)))
        t = W[r.integers(len(W))]; f0 = F('Anton-Regular.ttf', 60); f = F('Anton-Regular.ttf', int(60 * min(1.3, (w - 24) / f0.getlength(t)))); d.text((10 + w / 2, h * .29), t, font=f, fill='#fff6e0' if sum(c) < 500 else '#8a1a1a', anchor='mm', stroke_width=3, stroke_fill=tuple(int(v * .45) for v in c)); d.polygon([(10 + w * .12, 40), (10 + w * .22, 40), (10 + w * .16, h - 20), (10 + w * .10, h - 20)], fill=(255, 255, 255, 70))
        b = b.rotate(r.uniform(-7, 7), expand=True, resample=Image.BICUBIC); s = Image.new('RGBA', b.size, (0, 0, 0, 0)); s.putalpha(b.getchannel('A').point(lambda v: int(v * .55)))
        for ox in (0, S): im.paste(s, (int(x) + 12 - ox, int(y) + 14), s); im.paste(b, (int(x) - ox, int(y)), b)
    save('packs', np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32) + grain(1024, 1024, 3, 3)[..., None], 80)
def clothes():                                   # a shop's rail of clothes seen from the front; 2 m x 1 m
    S = 2048; r = np.random.default_rng(8); im = Image.new('RGB', (S, S // 2), '#211d1b'); d = ImageDraw.Draw(im); d.rectangle([0, 40, S, 52], fill='#a8a8a4')
    for x in np.arange(-60, S, 118):
        c = col(r, (.05, .7), (.25, .92)); w = r.uniform(95, 135); h = r.uniform(560, 860); x += r.uniform(-14, 14); k = tuple(int(v * .7) for v in c); d.polygon([(x + w * .5, 60), (x + w * .1, 110), (x - w * .05, 420 + r.uniform(-60, 60)), (x + w * .1, 430), (x + w * .06, 90 + h), (x + w * .98, 90 + h), (x + w * .92, 430), (x + w * 1.05, 420), (x + w * .9, 110)], fill=c); d.polygon([(x + w * .36, 74), (x + w * .5, 140), (x + w * .64, 74)], fill='#1a1614'); [d.line([(x + w * q, 180), (x + w * (q + r.uniform(-.1, .1)), 80 + h)], fill=k, width=7) for q in (.28, .55, .8)]; d.arc([x + w * .42, 30, x + w * .58, 66], 180, 360, fill='#c8c8c4', width=5)
        if r.random() < .3: [d.rectangle([x + w * .12, 180 + i * 60, x + w * .9, 200 + i * 60], fill=k) for i in range(int(h / 70))]
    save('clothes', np.asarray(im.resize((1024, 512), Image.LANCZOS), np.float32) + grain(512, 1024, 4, 3)[..., None], 80)
def books():                                     # comics to let, their backs in rows; 1 m x 1 m
    S = 1536; r = np.random.default_rng(9); im = Image.new('RGB', (S, S), '#2a221b'); d = ImageDraw.Draw(im); n = 5; h = S // n
    for j in range(n):
        x = 0; y1 = (j + 1) * h - 18
        while x < S:
            c = col(r, (.1, .8), (.45, .98)); m = int(r.integers(4, 18)); w = int(r.uniform(12, 22)); hh = int(h * r.uniform(.66, .8)); c2 = col(r, (0, .6), (.2, 1.))
            for i in range(m): d.rectangle([x, y1 - hh, x + w - 2, y1], fill=c); d.rectangle([x + 2, y1 - hh * .8, x + w - 5, y1 - hh * .4], fill=c2); x += w
            x += int(r.uniform(0, 14))
        d.rectangle([0, y1, S, (j + 1) * h], fill='#8a6a48')
    save('books', np.asarray(im.resize((768, 768), Image.LANCZOS), np.float32), 80)
def parts():                                     # a repairer's wall: tyres, tubes, tins of oil, chains; 2 m x 2 m
    S = 1536; r = np.random.default_rng(21); im = Image.new('RGB', (S, S), '#6e6a62'); d = ImageDraw.Draw(im)
    for i in range(7):
        x = 110 + i * 205 + r.uniform(-20, 20); y = r.uniform(180, 260); [d.ellipse([x - a, y - a, x + a, y + a], outline=c, width=w) for a, w, c in ((168, 38, '#1c1c1e'), (124, 7, '#4a4a4c'))]
    for j in range(3):
        y1 = 700 + j * 290; d.rectangle([0, y1, S, y1 + 20], fill='#4a4640'); x = 10
        while x < S - 40:
            c = col(r, (.4, .95), (.3, .9)); w = r.uniform(40, 110); hh = r.uniform(70, 190); d.rectangle([x, y1 - hh, x + w, y1], fill=c); d.rectangle([x + w * .15, y1 - hh * .7, x + w * .85, y1 - hh * .35], fill='#e8e2d2'); x += w + r.uniform(3, 30)
    save('parts', np.asarray(im.resize((768, 768), Image.LANCZOS), np.float32) + grain(768, 768, 4, 4)[..., None], 80)
if __name__ == '__main__':
    shelf(); packs(); clothes(); books(); parts()
    T_ = [cv2.resize(cv2.imread(f'tex/{n}.webp'), (480, 480 if n != 'clothes' else 240)) for n in ('shelf', 'packs', 'books', 'parts')]; cv2.imwrite('/home/claude/nbn/shots/goods.jpg', np.hstack(T_))
