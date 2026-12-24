"""pictures the school and the two streets wear, drawn here (nothing is cut out of a photograph): python3 pics.py"""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/'; T = 'tex/'
def fbm(h, w, cells, seed, o=4):
    r = np.random.default_rng(seed); a = np.zeros((h, w), np.float32); k = 0
    for i in range(o):
        n = cells * 2 ** i; g = r.random((n, n)).astype(np.float32); g = np.pad(g, ((1, 2), (1, 2)), mode='wrap'); s = cv2.resize(g, (int(w * (n + 3) / n), int(h * (n + 3) / n)), interpolation=cv2.INTER_CUBIC); ox, oy = int(w / n), int(h / n); a += s[oy:oy + h, ox:ox + w] * .5 ** i; k += .5 ** i
    return a / k
def grain(h, w, seed, s=1.): return np.random.default_rng(seed).normal(0, s, (h, w)).astype(np.float32)
def save(n, a, q=82): a = np.clip(a, 0, 255).astype(np.uint8); cv2.imwrite(f'{T}{n}.webp', a[..., ::-1] if a.ndim == 3 and a.shape[2] == 3 else a[..., [2, 1, 0, 3]] if a.ndim == 3 else a, [cv2.IMWRITE_WEBP_QUALITY, q]); print(n, a.shape, os.path.getsize(f'{T}{n}.webp') // 1000, 'kB')
def normal(n, h, k=2., q=80):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; v = np.stack([-dx, dy, np.ones_like(h)], 2); v /= np.linalg.norm(v, axis=2, keepdims=True); save(n, (v * .5 + .5) * 255, q)
def hx(c): return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
def tiles(S, n, seed, joint=3, soft=1.2):
    """n x n squares: (which, how far from the joint 0..1)"""
    y, x = np.mgrid[0:S, 0:S] + .5; c = S / n; i, j = (x // c).astype(int), (y // c).astype(int); dx, dy = np.minimum(x % c, c - x % c), np.minimum(y % c, c - y % c); d = np.minimum(dx, dy); return i, j, np.clip((d - joint / 2) / soft, 0, 1), dx, dy
def rtile():                                     # the yard's red tiles of 40 cm, each with nine raised squares; 1.6 m
    S = 1024; i, j, m, dx, dy = tiles(S, 4, 1, 5); r = np.random.default_rng(3); v = r.uniform(.86, 1.10, (4, 4))[j, i]; u = fbm(S, S, 5, 4); f = fbm(S, S, 40, 5); c = S / 4; y, x = np.mgrid[0:S, 0:S] + .5; q = c / 3; ex, ey = np.minimum(x % q, q - x % q), np.minimum(y % q, q - y % q); g = np.clip((np.minimum(ex, ey) - 1.5) / 2.5, 0, 1); a = hx('b0705c')[None, None] * (v * (.80 + .34 * u) * (.92 + .16 * f) * (.80 + .20 * g))[..., None]; a = a * m[..., None] + hx('8a7a6e') * (.75 + .4 * f[..., None]) * (1 - m[..., None]); d = np.clip((fbm(S, S, 3, 9) - .58) / .2, 0, 1)[..., None]; a = a * (1 - .30 * d) + hx('6e625a') * .30 * d + grain(S, S, 6, 3.)[..., None]; save('rtile', a); normal('rtile_n', m * 1.2 + g * .8 + f * .3, 2.)
def redbrick():                                  # small red bricks laid flat (the path beside the kerb, 2010), with a flower pressed in; 1 m
    S = 512; i, j, m, dx, dy = tiles(S, 5, 1, 4); y, x = np.mgrid[0:S, 0:S] + .5; c = S / 5; u, v = (x % c) / c - .5, (y % c) / c - .5; rr = np.hypot(u, v); an = np.arctan2(v, u); pet = .27 + .10 * np.cos(4 * an); fl = np.clip((pet - rr) / .03, 0, 1) * np.clip((rr - .10) / .03, 0, 1); f = fbm(S, S, 30, 2); t = np.random.default_rng(1).uniform(.85, 1.12, (5, 5))[j, i]; a = hx('b5705f')[None, None] * (t * (.85 + .3 * f))[..., None]; a = a * (1 - .35 * fl[..., None]) + hx('d9a08c') * .35 * fl[..., None]; a = a * m[..., None] + hx('8d8178') * (1 - m[..., None]); save('redbrick', a + grain(S, S, 3, 3)[..., None])
def smallsq():                                   # grey squares of 10 cm (the walks of 2013-14); 1 m
    S = 512; i, j, m, dx, dy = tiles(S, 10, 1, 4, 1.4); f = fbm(S, S, 24, 7); t = np.random.default_rng(5).uniform(.84, 1.12, (10, 10))[j, i]; a = hx('8f8b85')[None, None] * (t * (.82 + .36 * f))[..., None]; a = a * m[..., None] + hx('5a5650') * (1 - m[..., None]); save('smallsq', a + grain(S, S, 8, 4)[..., None]); normal('smallsq_n', m + f * .3, 2.)
def gflower():                                   # the galleries' cement tiles, by eye from the picture of 20/11/2001: white crosses and small white lozenges at the tiles' corners in turn, white hexagons between, on green; four tiles of 20 cm
    S = 1024; c = S / 2; im = Image.new('RGB', (S, S), '#86a18a'); d = ImageDraw.Draw(im); w, dk = '#dcd8ca', '#5f7d66'
    def poly(P, fill, edge=16): d.polygon(P, fill=fill); d.line([*P, P[0], P[1]], fill=dk, width=edge, joint='curve')
    def hexa(x, y, r, q, turn): poly([(x + (r * u if not turn else q * v), y + (q * v if not turn else r * u)) for u, v in ((-1, 0), (-.48, -1), (.48, -1), (1, 0), (.48, 1), (-.48, 1))], w)
    for i in range(-1, 4):
        for j in range(-1, 4):
            x, y = i * c, j * c
            if (i + j) % 2 == 0:
                for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): a, t = .36 * c, .065 * c; poly([(x + sx * (0) , y + sy * t * 1.4), (x + sx * (a - t), y + sy * (a + t)), (x + sx * (a + t), y + sy * (a - t)), (x + sx * t * 1.4, y)], w, 10)
            else: hexa(x, y, .15 * c, .11 * c, 0)
            hexa(x + c / 2, y, .24 * c, .21 * c, 0); hexa(x, y + c / 2, .24 * c, .21 * c, 1)
    S = 512; a = np.array(im.resize((S, S), Image.LANCZOS), np.float32); f = fbm(S, S, 6, 3); f2 = fbm(S, S, 40, 4); y, x = np.mgrid[0:S, 0:S]; c = S / 2; j = np.minimum(np.minimum(x % c, c - x % c), np.minimum(y % c, c - y % c)); m = np.clip((j - .6) / 1.2, 0, 1)[..., None]; a = a * (.78 + .26 * f + .10 * f2)[..., None]; a = a * m + hx('8a8478') * (1 - m); save('gflower', a + grain(S, S, 9, 2)[..., None])
def medal():                                     # the stage's front: tiles of 20 cm, a brown-pink flower in a ring; two by two
    S = 256; y, x = np.mgrid[0:S, 0:S] + .5; c = S / 1; u, v = x / c - .5, y / c - .5; r = np.hypot(u, v); an = np.arctan2(v, u); a = np.ones((S, S, 3), np.float32) * hx('d9c3b4'); ring = np.clip((.045 - np.abs(r - .40)) / .012, 0, 1); pet = np.clip((.30 + .07 * np.cos(8 * an) - r) / .015, 0, 1) * np.clip((r - .09) / .015, 0, 1); lob = np.clip((np.cos(8 * an) + .72) / .12, 0, 1); cr = np.clip((.10 - np.hypot(np.abs(u) - .5, np.abs(v) - .5)) / .015, 0, 1)
    for k, col, q in ((ring, '9a5f52', .9), (pet * lob, 'a86a5c', .95), (np.clip((.085 - r) / .012, 0, 1), '7d463c', .95), (cr, '8f584c', .9)): a = a * (1 - q * k[..., None]) + hx(col) * q * k[..., None]
    j = np.minimum(np.minimum(x, S - x), np.minimum(y, S - y)); m = np.clip((j - 1.5) / 1.5, 0, 1)[..., None]; a = a * m + hx('8f8478') * (1 - m); save('medal', a * (.9 + .15 * fbm(S, S, 8, 3))[..., None])
def fret():                                      # the steps' risers: a Greek key
    S = 256; im = Image.new('RGB', (S, S), '#d8c6b6'); d = ImageDraw.Draw(im); q = S // 8; d.line([(0, q * 7), (q * 7, q * 7), (q * 7, q), (q, q), (q, q * 5), (q * 5, q * 5), (q * 5, q * 3), (q * 3, q * 3)], fill='#8f584c', width=q * 3 // 4); d.line([(q * 7, q * 7), (S, q * 7)], fill='#8f584c', width=q * 3 // 4); save('fret', np.array(im, np.float32))
def travert():                                   # beige stone in long bands (the corner house of 2013-14); 1.6 x .8 m
    H, W = 512, 1024; y, x = np.mgrid[0:H, 0:W].astype(np.float32); w = fbm(H, W, 3, 11) * 60 + fbm(H, W, 8, 12) * 16; b = np.sin((y + w) / 11.) * .5 + np.sin((y * 1.7 + w * 1.6) / 27.) * .7 + np.sin((y + w) / 4.3) * .22; a = hx('cbbba6')[None, None] * (1 + .055 * b + .05 * (fbm(H, W, 60, 13) - .5))[..., None]; a[..., 0] += b * 2.; j = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)); m = np.clip((j - 1.) / 1.5, 0, 1)[..., None]; a = a * m + hx('6e6458') * (1 - m); save('travert', a)
def carved():                                    # the bronze gates: bars, scrolls and a round shield, holes between them
    W, H = 512, 1024; im = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c1, c2, c3 = (126, 98, 56, 255), (92, 70, 40, 255), (160, 130, 80, 255); W2, H2 = W * 2, H * 2
    for x in np.linspace(70, W2 - 70, 9): d.line([(x, 40), (x, H2 - 40)], fill=c2, width=16)
    def scroll(cx, cy, r, s0, turn, w):
        P = [(cx + r * (1 - t * .82) * np.cos(s0 + turn * t * 7.2), cy + r * (1 - t * .82) * np.sin(s0 + turn * t * 7.2)) for t in np.linspace(0, 1, 60)]; d.line(P, fill=c1, width=w, joint='curve'); d.line([(p[0] - 4, p[1] - 5) for p in P], fill=c3, width=max(3, w // 4), joint='curve'); q = P[-1]; d.ellipse([q[0] - w, q[1] - w, q[0] + w, q[1] + w], fill=c3)
    for sy in (1, -1):
        for sx in (1, -1):
            f = lambda x, y: (W2 / 2 + sx * x, H2 / 2 + sy * y)
            for x, y, r, s0, tn in ((150, 780, 130, .3, 1), (300, 600, 120, 2., -1), (170, 480, 110, 4., 1), (330, 860, 90, 1., 1), (360, 420, 80, 3., -1)): cx, cy = f(x, y); scroll(cx, cy, r, s0 if sx > 0 else np.pi - s0, tn * sx * sy, 26)
    for r, w, c in ((330, 30, c1), (270, 12, c3), (230, 40, c1), (170, 10, c3), (120, 60, c1)): d.ellipse([W2 / 2 - r, H2 / 2 - r, W2 / 2 + r, H2 / 2 + r], outline=c, width=w)
    for a in np.linspace(0, 2 * np.pi, 28, endpoint=False): d.line([(W2 / 2 + 225 * np.cos(a), H2 / 2 + 225 * np.sin(a)), (W2 / 2 + 330 * np.cos(a), H2 / 2 + 330 * np.sin(a))], fill=c1, width=14)
    d.ellipse([W2 / 2 - 70, H2 / 2 - 70, W2 / 2 + 70, H2 / 2 + 70], fill=c3)
    for q, c in ((0, c2), (16, c1), (40, c3), (48, c2)): d.rectangle([q, q, W2 - 1 - q, H2 - 1 - q], outline=c, width=14)
    a = np.array(im.resize((W // 2, H // 2), Image.LANCZOS)); rgb = a[..., :3].copy(); rgb[a[..., 3] < 20] = (92, 70, 40); save('carved', np.dstack([rgb, np.where(a[..., 3] > 110, 255, 0)]), 80)
def xep():                                       # a folding iron gate drawn shut: uprights and the crossed bars behind them; 1 x 1 m
    S = 512; im = Image.new('RGB', (S * 2, S * 2), '#26282a'); d = ImageDraw.Draw(im); n = 9; w = S * 2 / n
    for r in range(2):
        for i in range(-1, n + 1):
            for s in (1, -1): x = i * w; y0 = r * S; d.line([(x, y0 + (0 if s > 0 else S)), (x + w * 2, y0 + (S if s > 0 else 0))], fill='#8a8d90', width=9)
    for i in range(n + 1): x = i * w; d.rectangle([x - 22, 0, x + 22, S * 2], fill='#a9acae'); d.line([(x - 8, 0), (x - 8, S * 2)], fill='#c9cbcc', width=6); d.line([(x + 18, 0), (x + 18, S * 2)], fill='#6b6e70', width=6)
    a = np.array(im.resize((S // 2, S // 2), Image.LANCZOS), np.float32); save('xep', a)
def roller():                                    # a roller shutter: ribs of 8 cm; 1 m high
    S = 256; y = (np.arange(S) + .5) / S * 12; f = y % 1; v = .80 + .26 * np.sin(np.pi * f) ** .7 - .34 * np.clip((f - .90) / .08, 0, 1); a = np.tile(v[:, None], (1, S))[..., None] * 214 * np.ones(3); save('roller', a * (.96 + .08 * fbm(S, S, 5, 1))[..., None]); normal('roller_n', np.tile((np.sin(np.pi * f) ** .6)[:, None], (1, S)).astype(np.float32), 5.)
def chain():                                     # wire net, one mesh 6 cm, four by four
    S = 256; im = Image.new('L', (S * 4, S * 4), 0); d = ImageDraw.Draw(im); n = 4; w = S * 4 / n
    for i in range(-n, 2 * n): d.line([(i * w, 0), (i * w + S * 4, S * 4)], fill=255, width=22); d.line([(i * w, S * 4), (i * w + S * 4, 0)], fill=255, width=22)
    a = np.array(im.resize((S, S), Image.LANCZOS)); save('chain', np.dstack([np.full((S, S, 3), 226, np.uint8), np.where(a > 96, 255, 0).astype(np.uint8)]), 85)
def grass():                                     # a mown lawn; 2 m
    S = 512; f, g = fbm(S, S, 5, 3), fbm(S, S, 40, 4); r = np.random.default_rng(2); im = np.zeros((S, S, 3), np.uint8); im[:] = (68, 84, 40)
    for _ in range(26000): x, y = r.integers(0, S, 2); a = r.uniform(-2.4, -.7); l = r.uniform(5, 12); c = np.array((92, 116, 50)) * r.uniform(.66, 1.32) * (1 if r.random() < .93 else np.array([1.25, 1.1, .8])); cv2.line(im, (int(x), int(y)), (int(x + l * np.cos(a)), int(y + l * np.sin(a))), tuple(int(v) for v in np.clip(c, 0, 255)), 1)
    save('grass', im.astype(np.float32) * (.80 + .22 * f + .14 * g)[..., None], 80)
def hedge():                                     # a clipped hedge's skin; 1 m
    S = 512; r = np.random.default_rng(6); im = np.zeros((S, S, 3), np.uint8); im[:] = (26, 36, 16)
    for q in range(9000):
        x, y = r.integers(0, S, 2); k = q / 9000; c = np.array((78, 104, 40)) * (.45 + .75 * k) * r.uniform(.8, 1.2); a = r.uniform(0, 6.28); l, w = r.uniform(5, 9), r.uniform(2.4, 4)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -12 < x + ox < S + 12 and -12 < y + oy < S + 12: cv2.ellipse(im, (int(x + ox), int(y + oy)), (int(l), int(w)), np.degrees(a), 0, 360, tuple(int(v) for v in np.clip(c, 0, 255)), -1, cv2.LINE_AA)
    save('hedge', im.astype(np.float32), 80)
if __name__ == '__main__': [f() for f in (rtile, redbrick, smallsq, gflower, medal, fret, travert, carved, xep, roller, chain, grass, hedge)]
