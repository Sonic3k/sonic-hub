"""Ten tube houses' fronts, drawn (4.2 m by 17 m each, side by side), and which of their windows are lit in the evening"""
import sys; sys.path.insert(0, '/home/claude/sch/make')
from texbase import *; from PIL import Image, ImageDraw
N, W, H = 10, 200, 810; S = 2; r = np.random.default_rng(11)
A = Image.new('RGB', (N * W * S, H * S)); E = Image.new('RGB', (N * W * S, H * S)); d = ImageDraw.Draw(A); e = ImageDraw.Draw(E); m = H * S / 17.
rgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)); PAL = ['#d9cda6', '#cdb877', '#c9c4b4', '#b9c4b4', '#d6b48c', '#e0d9c4', '#c2b28a', '#aebcc4', '#d9c79a', '#c4a872']; dk = lambda c, k: tuple(int(v * k) for v in c)
for n in range(N):
    x0 = n * W * S; X = lambda x: x0 + x * m * (4.2 / 4.2) * (W * S / (4.2 * m)); Y = lambda y: H * S - y * m; c = rgb(PAL[n]); d.rectangle([x0, 0, x0 + W * S, H * S], c); R = lambda a, b, p, q, col, im=d: im.rectangle([X(a), Y(q), X(p), Y(b)], col)
    lit = lambda a, b, p, q: R(a, b, p, q, [(255, 214, 150), (235, 240, 255), (255, 196, 120)][int(r.integers(3))], e) if r.random() < .5 else None
    g = int(r.integers(3)); R(.15, 0, 4.05, 2.9, (52, 48, 44)) 
    if g == 0: [d.line([(X(.2), Y(y)), (X(4.0), Y(y))], dk((150, 152, 150), .7), 2) for y in ()]; R(.2, .02, 4.0, 2.8, (142, 146, 144)); [d.line([(X(.2), Y(y)), (X(4.), Y(y))], (108, 112, 110), 2) for y in np.arange(.1, 2.8, .1)]
    elif g == 1: [R(.25 + i * .62, .05, .82 + i * .62, 2.7, (96, 112, 100)) for i in range(6)]
    else: R(.2, .02, 4., 2.8, (44, 40, 36)); R(.3, .02, 1.7, 1.1, (120, 90, 60)); R(.1, 2.85, 4.1, 3.4, [(170, 44, 40), (44, 92, 150), (52, 110, 74)][int(r.integers(3))]); lit(.3, .4, 3.9, 2.7)
    y = 3.7; k = int(r.integers(4))
    while y < 16.9:
        R(0, y - .32, 4.2, y - .16, dk(c, .82)); t = (k + int(y)) % 4 if n % 2 else k
        if t == 0: R(.9, y + .02, 3.3, y + 2.35, (74, 58, 50)); R(1., y + .1, 2.06, y + 2.25, (60, 70, 70)); R(2.14, y + .1, 3.2, y + 2.25, (60, 70, 70)); [d.line([(X(q), Y(y - .1)), (X(q), Y(y + .85))], (206, 208, 206), 3) for q in np.arange(.1, 4.2, .16)]; d.line([(X(.05), Y(y + .88)), (X(4.15), Y(y + .88))], (214, 216, 214), 5); lit(1., y + .1, 3.2, y + 2.25)
        elif t == 1: R(.6, y + .7, 2., y + 2.2, (84, 100, 92)); R(2.3, y + .7, 3.7, y + 2.2, (84, 100, 92)); [R(a, y + .76, a + .3, y + 2.14, (60, 78, 72)) for a in (.66, 1.02, 1.38, 2.36, 2.72, 3.08)]; R(.5, y + .56, 3.8, y + .66, dk(c, 1.1)); lit(.7, y + .8, 1.9, y + 2.1)
        elif t == 2: R(.3, y + .1, 3.9, y + 2.3, (58, 62, 62)); [d.line([(X(q), Y(y)), (X(q), Y(y + 2.4))], (150, 152, 148), 3) for q in np.arange(.2, 4.05, .18)]; [d.line([(X(.2), Y(q)), (X(4.), Y(q))], (150, 152, 148), 3) for q in np.arange(y, y + 2.5, .4)]; R(.2, y - .1, 4., y + .1, (120, 74, 60)); lit(.4, y + .3, 3.8, y + 2.2)
        else: R(1.2, y + .02, 3., y + 2.4, (92, 66, 48)); R(1.3, y + .1, 2.06, y + 2.3, (120, 92, 66)); R(2.14, y + .1, 2.9, y + 2.3, (120, 92, 66)); R(.05, y - .16, 4.15, y + .78, dk(c, 1.12)); [R(q, y - .06, q + .16, y + .66, dk(c, .62)) for q in np.arange(.2, 4., .3)]; lit(1.3, y + .9, 2.9, y + 2.3)
        if r.random() < .5: a = r.uniform(.1, 3.2); R(a, y + 2.45, a + .8, y + 2.95, (208, 208, 202)); d.ellipse([X(a + .16), Y(y + 2.92), X(a + .16) + .42 * m, Y(y + 2.92) + .42 * m], (120, 122, 120))
        y += 3.35
a = np.array(A.resize((N * W, H), Image.LANCZOS)).astype(np.float32); f = fbm(H, N * W, 6, 30, 5, 5, .6); s = noise(H, N * W, 5, 220, 9); st = np.clip((s - .6) * 2.4, 0, 1) * fbm(H, N * W, 5, 12, 8, 3); a = a * (.80 + .34 * f[..., None]) * (1 - .34 * st[..., None]); save('facs', a, 84); save('facs_e', np.array(E.resize((N * W, H), Image.LANCZOS)).astype(np.float32) * .8, 78)
