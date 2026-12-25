"""python3 stuff.py : what things made by hand in a quarter wear (engine/city/stuff.js): cells of 512, eight a row → ../../world/khu/stuff.webp (colour), stuff-cut.webp (what of a cell is there), stuff.json
(names, metres a cell covers, how much of the sky it gives back). White or grey cells take the tone a wall is given; the coloured ones are as they are. Nothing in it is copied from a picture: after
photographs, painted here."""
import json, os, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
S = 512; y, x = np.mgrid[0:S, 0:S].astype(float); enc = lambda a: np.where(a <= .0031308, 12.92 * a, 1.055 * np.clip(a, 1e-9, 1) ** (1 / 2.4) - .055); rng = np.random.default_rng(3)
def noise(lo, hi, seed, p=1., ax=1.):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); b, a = np.meshgrid(np.fft.fftfreq(S) * S * ax, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(a, b); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
def col(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
flat = lambda h, *l: np.ones((S, S, 1)) * col(h) * np.clip(1 + sum(n[..., None] * k for n, k in l), .15, 2.4)
def over(a, b, m): m = np.clip(m, 0, 1)[..., None]; return a * (1 - m) + (col(b) if isinstance(b, str) else b) * m
grain, fine, mid, wide = noise(60, 256, 1, .2), noise(20, 90, 2, .6), noise(5, 24, 3), noise(1, 5, 4); streak = noise(6, 60, 5, .7, 9.); CELLS, META = [], []
def cell(name, w, h, pic, cut=None, shine=0.): CELLS.append((np.clip(enc(np.clip(pic, 0, 1)), 0, 1) * 255 + .5, np.full((S, S), 255.) if cut is None else np.clip(cut, 0, 1) * 255)); META.append([name, w, h, shine])
def grid(nx, ny, j, shift=0.): w, h = S / nx, S / ny; bj = (y // h).astype(int); q = x / w + shift * (bj % 2); bi = np.floor(q).astype(int) % nx; u, v = (q % 1) * w, y % h; d = np.minimum(np.minimum(u, w - u), np.minimum(v, h - v)); return bi, bj, u, v, np.clip((j - d) / j, 0, 1)
def draw(bg, f, k=2): im = Image.new('RGB', (S * k, S * k), bg); f(ImageDraw.Draw(im), k, im); a = cv2.resize(np.asarray(im), (S, S), interpolation=cv2.INTER_AREA) / 255.; return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def mask(f, k=3): im = Image.new('L', (S * k, S * k), 0); f(ImageDraw.Draw(im), k); return cv2.resize(np.asarray(im), (S, S), interpolation=cv2.INTER_AREA) / 255.
dirt = np.clip(.5 + .5 * mid + .5 * wide, 0, 1); foot = np.clip((y / S - .86) / .14, 0, 1); head = np.clip((.16 - y / S) / .16, 0, 1)
cell('plain', 2, 2, flat('#f2f2f0', (grain, .035), (wide, .03)))
cell('plaster', 4, 4, over(flat('#f0eee8', (grain, .05), (mid, .035), (wide, .05)), '#8b8272', np.clip(streak * .5 - .55, 0, 1) * .35))
cell('aged', 4, 4, over(over(flat('#efece2', (grain, .07), (mid, .07), (wide, .09)), '#4a463c', np.clip(streak * .45 + head * 1.1 - .55, 0, 1) * .75), '#5d5644', foot * (.5 + .3 * mid) + np.clip(noise(3, 14, 9) - 1.2, 0, 1) * .5))
sp = noise(110, 256, 11, .05); cell('washed', 1.2, 1.2, over(flat('#c9c6be', (grain, .06), (wide, .06)), '#4d4b48', np.clip(sp - .9, 0, 1) * .8) + np.clip(-sp - 1.1, 0, 1)[..., None] * .25)
_, bj, _, v, j = grid(1, 10, 2.2); cell('concrete', 3, 3, over(over(flat('#c9c5ba', (grain, .08), (mid, .06), (wide, .08)) * (1 + .05 * np.random.default_rng(6).normal(size=10)[bj][..., None]), '#6b675d', j * .35), '#57534a', np.clip(streak * .5 - .5, 0, 1) * .5))
bi, bj, u, v, j = grid(2, 2, 2.0); cell('slabs', 1.2, 1.2, over(flat('#bdbab3', (grain, .10), (sp, .06)) * (1 + .06 * np.random.default_rng(7).normal(size=(2, 2))[bj, bi][..., None]), '#55524c', j * .7), None, .10)
bi, bj, u, v, j = grid(5, 14, 3.4, .5); t = np.array([col(c) for c in ('#a55a41', '#9a4e39', '#b26a4d', '#8d4835')])[np.random.default_rng(8).integers(4, size=(14, 5))][bj, bi]; cell('brick', 1.2, 1.2, over(t * (1 + .10 * grain + .08 * mid)[..., None], '#a59a88', j * .8))
bi, bj, u, v, j = grid(6, 1, 2.4); cell('wood', 1.2, 2.4, over(flat('#c9b08c', (noise(8, 120, 12, .6, 10.), .16), (wide, .08)) * (1 + .08 * np.random.default_rng(9).normal(size=6)[bi][..., None]), '#3d2f20', j * .8))
cell('steel', 1, 1, over(flat('#ececea', (grain, .03), (wide, .05)), '#6b4a33', np.clip(noise(5, 40, 13, .8) - 1.75, 0, 1) * .8), None, .06)
rib = .5 + .5 * np.sin(x / S * 2 * np.pi * 10); cell('sheet', 1.6, 3, over(flat('#e4e4e0', (wide, .06), (fine, .03)) * (.62 + .42 * rib)[..., None], '#8a5636', np.clip(streak * .6 - .7, 0, 1) * .5))
q = (y / S * 9) % 1; r = np.abs(((x / S * 9 + .5 * (np.floor(y / S * 9) % 2)) % 1) - .5) * 2; cell('clay', 1.5, 1.5, flat('#a4553c', (grain, .08), (mid, .12), (wide, .10)) * (.55 + .55 * q ** .6)[..., None] * (.75 + .3 * np.clip((1 - r) * 5, 0, 1))[..., None])
bi, bj, u, v, j = grid(8, 10, 2.2, .5); cell('slate', 1.5, 1.5, over(flat('#6b7076', (grain, .08), (mid, .09)) * (1 + .13 * np.random.default_rng(10).normal(size=(10, 8))[bj, bi][..., None]) * (.72 + .4 * v / (S / 10))[..., None], '#24272a', j * .7))
cell('glass', 3, 3, flat('#26323a', (wide, .16), (noise(1, 3, 14), .12)), None, .85)
def win(d, k, im):
    d.rectangle([0, 0, S * k, S * k], fill='#e9e7e0')
    for a in (0, 1):
        x0 = (22 + a * 238) * k; d.rectangle([x0, 22 * k, x0 + 230 * k, 490 * k], fill='#d6d3ca')
        for r_ in range(4): d.rectangle([x0 + 20 * k, (40 + r_ * 112) * k, x0 + 210 * k, (138 + r_ * 112) * k], fill='#1f2a30' if (r_ + a) % 3 else '#2b3941')
    d.rectangle([253 * k, 20 * k, 259 * k, 492 * k], fill='#a9a69d')
cell('window', 1.2, 1.7, draw('#ffffff', win), None, .3)
def louv(d, k, im):
    d.rectangle([0, 0, S * k, S * k], fill='#efefec')
    for a in (0, 1):
        x0 = (8 + a * 252) * k; d.rectangle([x0, 6 * k, x0 + 244 * k, 506 * k], fill='#f4f4f1', outline='#8b8b88', width=3 * k)
        for r_ in range(30): yy = (30 + r_ * 15.4) * k; d.rectangle([x0 + 26 * k, yy, x0 + 218 * k, yy + 15 * k], fill='#dededa'); d.rectangle([x0 + 26 * k, yy + 9 * k, x0 + 218 * k, yy + 15 * k], fill='#6f6f6c')
        d.rectangle([x0 + 20 * k, 250 * k, x0 + 224 * k, 266 * k], fill='#f4f4f1')
cell('louvre', 1.1, 1.7, over(draw('#ffffff', louv), '#5d4a34', np.clip(streak * .5 - .8, 0, 1) * .5))
def rails(d, k):      # a panel 2.4 m by 1.8: flat bars with spear heads, two rails, a circle between them now and then
    for i in range(16): a = (16 + i * 32) * k; d.rectangle([a - 3.2 * k, 34 * k, a + 3.2 * k, 512 * k], fill=255); d.polygon([(a - 8 * k, 40 * k), (a, 6 * k), (a + 8 * k, 40 * k)], fill=255)
    for b in (62, 118, 448): d.rectangle([0, (b - 5) * k, 512 * k, (b + 5) * k], fill=255)
    for i in range(8): a = (32 + i * 64) * k; d.ellipse([a - 14 * k, 76 * k, a + 14 * k, 104 * k], outline=255, width=5 * k)
cell('rails', 2.4, 1.8, flat('#e9e9e6', (grain, .05), (mid, .06)), mask(rails))
d1, d2 = np.abs(((x + y) / S * 14) % 1 - .5), np.abs(((x - y) / S * 14) % 1 - .5); cell('mesh', 1, 1, flat('#d9d9d6', (grain, .06)), np.clip((np.maximum(d1, d2) - .44) / .03, 0, 1))
def leafy(tones, n, lo, hi, seed, base, long=.5):
    a = (np.ones((S, S, 3)) * col(base)).astype(np.float32); r = np.random.default_rng(seed); T = [col(c) for c in tones]
    for k in range(n):
        p = r.random(2) * S; l = r.uniform(lo, hi); an = r.random() * 180; c = T[r.integers(len(T))] * r.uniform(.45, 1.15) * (.5 + .6 * k / n)
        for dx in (-S, 0, S):
            for dz in (-S, 0, S):
                q = (p[0] + dx, p[1] + dz)
                if -40 < q[0] < S + 40 and -40 < q[1] < S + 40: cv2.ellipse(a, (q, (l, l * long), an), tuple(float(v) for v in c), -1, cv2.LINE_AA)
    return a.astype(float)
cell('hedge', .9, .9, leafy(['#5f7f37', '#6f9141', '#4d6b2d', '#83a24c'], 1500, 14, 26, 21, '#1d2912'))
cell('conifer', 1, 1, leafy(['#4a6a38', '#567a40', '#3c5a2f', '#64863f'], 2600, 16, 34, 22, '#152010', .16))
def frond(d, k):
    r = np.random.default_rng(5)
    for q in range(15):
        a = -np.pi / 2 + (q - 7) * .20 + r.normal() * .05; L = r.uniform(330, 470); p = np.array([256., 508.]); prev = p
        for s in range(1, 23): f = s / 22; b = a + np.sign(a + np.pi / 2) * f * f * .8; prev = p; p = p + np.array([np.cos(b), np.sin(b)]) * L / 22; w = 4 * (1 - f) + 1.2; d.line([tuple(prev * k), tuple(p * k)], fill=255, width=int(w * k)); n = np.array([-np.sin(b), np.cos(b)]); l = 74 * np.sin(np.pi * min(1, f * .95 + .08)) + 8; [d.polygon([tuple(p * k), tuple((p + n * g * l * .5 + np.array([np.cos(b), np.sin(b)]) * l * .42 + n * g * 3) * k), tuple((p + n * g * l + np.array([np.cos(b), np.sin(b)]) * l * .75) * k), tuple((p + n * g * l * .5 + np.array([np.cos(b), np.sin(b)]) * l * .25 - n * g * 3) * k)], fill=255) for g in (1, -1)]
m = mask(frond, 2); cell('frond', 2.2, 2.2, flat('#6d9140', (noise(10, 80, 23, .5), .25), (wide, .1)) * (.35 + .75 * (1 - y / S))[..., None], m)
def lattice(d, k):    # the station's pierced front: bars that turn round squares, wheel beside wheel
    n = 2; w = 512 // n; t = 34
    for i in range(n):
        for j_ in range(n):
            ox, oy = i * w, j_ * w; R = lambda a, b, c, e: d.rectangle([(ox + a) * k, (oy + b) * k, (ox + c) * k, (oy + e) * k], fill=255); R(0, 0, w, t // 2); R(0, w - t // 2, w, w); R(0, 0, t // 2, w); R(w - t // 2, 0, w, w); q = w // 2
            for a, b, c, e in ((q - t // 2, 0, q + t // 2, 92), (w - 92, q - t // 2, w, q + t // 2), (q - t // 2, w - 92, q + t // 2, w), (0, q - t // 2, 92, q + t // 2)): R(a, b, c, e)
            for a, b, c, e in ((66, 66, 190, 66 + t), (190 - t, 66, 190, 190), (66, 190 - t, 190, 190), (66, 66, 66 + t, 190)): R(a, b, c, e)
cell('lattice', 1.16, 1.16, over(flat('#cfcbc0', (grain, .07), (mid, .08), (wide, .06)), '#5b574c', np.clip(streak * .5 - .4, 0, 1) * .5), mask(lattice))
bi, bj, u, v, j = grid(1, 5, 9); cell('slats', .5, .5, over(flat('#cfcfca', (noise(8, 90, 24, .6, .1), .08)), '#26241f', j * .95))
from importlib import util
r = np.random.default_rng(14); n = 40; P = r.random((n, 2)) * S; best = np.full((S, S), 1e9); sec = best.copy(); who = np.zeros((S, S), int)
for i, (a, c) in enumerate(P):
    for dx in (-S, 0, S):
        for dz in (-S, 0, S): dd = np.hypot((x - a - dx) * .8, y - c - dz); mm = dd < best; sec = np.where(mm, best, np.minimum(sec, dd)); who = np.where(mm, i, who); best = np.where(mm, dd, best)
T = np.array([col(c) for c in ('#8a867c', '#7b776d', '#969085', '#6f6b62', '#857a69')])[r.integers(5, size=n)]; cell('rubble', 2.4, 2.4, over(over(T[who] * (1 + .18 * mid + .12 * grain)[..., None], '#a29b8b', np.clip((7 - (sec - best)) / 4, 0, 1)), '#454a2c', np.clip(noise(3, 20, 77) * .4 - .1, 0, 1) * .5))
bi, bj, u, v, j = grid(2, 2, 1.6); cell('terrazzo', 1.2, 1.2, over(over(flat('#b9b2a4', (wide, .04)), '#6f675b', np.clip(sp - .7, 0, 1) * .7), '#7d766a', j * .6), None, .35)
bi, bj, u, v, j = grid(16, 1, 2.); cell('strips', 1.6, 3, over(flat('#4b2f22', (noise(4, 60, 26, .6, 9.), .18)) * (1 + .1 * np.random.default_rng(12).normal(size=16)[bi][..., None]), '#0f0a08', j), None, .30)
cell('stripes', 1.2, 1.2, np.where((((x / S * 4) % 1) < .5)[..., None], col('#f3f1ea'), col('#9a9a98')) * (1 + .04 * grain + .05 * wide)[..., None])
def dial(d, k, im):
    c = 256 * k; d.rectangle([0, 0, S * k, S * k], fill='#e8e4d8'); d.ellipse([c - 236 * k, c - 236 * k, c + 236 * k, c + 236 * k], fill='#f7f5ee', outline='#33312d', width=12 * k)
    for h in range(60): a = h * np.pi / 30; l = 40 if h % 5 == 0 else 14; w = 13 if h % 5 == 0 else 5; d.line([(c + np.cos(a) * 216 * k, c + np.sin(a) * 216 * k), (c + np.cos(a) * (216 - l) * k, c + np.sin(a) * (216 - l) * k)], fill='#22211e', width=w * k)
    for a, l, w in ((-2.2, 120, 18), (-.55, 178, 12)): d.line([(c, c), (c + np.cos(a) * l * k, c + np.sin(a) * l * k)], fill='#22211e', width=w * k)
cell('dial', 1, 1, draw('#ffffff', dial))
def coach(bands, frame, win_, step):
    """one bay of a carriage's side, 1.9 m by 2.7: bands of paint from the roof down, a window with its frame"""
    def f(d, k, im):
        for a, b, c in bands: d.rectangle([0, a * S * k, S * k, b * S * k], fill=c)
        d.rounded_rectangle([96 * k, 128 * k, 416 * k, 296 * k], 12 * k, fill=frame); d.rounded_rectangle([108 * k, 139 * k, 404 * k, 285 * k], 9 * k, fill=win_); d.rectangle([108 * k, 180 * k, 404 * k, 186 * k], fill=frame); d.polygon([(120 * k, 285 * k), (200 * k, 186 * k), (240 * k, 186 * k), (160 * k, 285 * k)], fill='#46545c')
    a = draw('#808080', f); a *= (1 + .03 * grain + .04 * wide)[..., None]; a = over(a, '#4b4133', np.clip((y / S - .72) * 1.7, 0, 1) * (.5 + .2 * mid) + np.clip(streak * .5 - .75, 0, 1) * .3); cell(step, 1.9, 2.7, a, None, .05)
coach([(0, .62, '#2f5a43'), (.62, .67, '#d9b640'), (.67, 1, '#2b523d')], '#a9b0a8', '#1d2629', 'coach98')          # dark green, a yellow line
coach([(0, .16, '#c0392f'), (.16, .22, '#efe9dc'), (.22, .60, '#b7322a'), (.60, .72, '#efe9dc'), (.72, 1, '#a82c26')], '#d9d6cf', '#1d2629', 'coach03')   # red, two white bands
coach([(0, .20, '#28517f'), (.20, .62, '#d9d3bd'), (.62, .70, '#c33a2c'), (.70, 1, '#28517f')], '#8f9698', '#1d2629', 'coach09')     # blue and cream
coach([(0, .18, '#1f3f7a'), (.18, .60, '#f0efea'), (.60, .66, '#c4322b'), (.66, 1, '#1f3f7a')], '#2a3036', '#141b20', 'coach15')       # white, blue below, a red line
def door(d, k, im): d.rectangle([0, 0, S * k, S * k], fill='#d9d9d6'); d.rounded_rectangle([110 * k, 40 * k, 402 * k, 505 * k], 14 * k, fill='#c4c4c0', outline='#55554f', width=6 * k); d.rounded_rectangle([170 * k, 90 * k, 342 * k, 250 * k], 10 * k, fill='#1d2629'); [d.rectangle([(a - 6) * k, 200 * k, (a + 6) * k, 470 * k], fill='#e8c23a') for a in (70, 442)]
cell('coachdoor', 1.2, 2.7, draw('#ffffff', door) * (1 + .04 * wide)[..., None])
v = np.abs(((y / S * 22) % 1) - .5) * 2; cell('grille', 1, 1, flat('#d8d8d4', (grain, .04)) * (.18 + .82 * np.clip(v * 1.6 - .3, 0, 1))[..., None])
cell('cloth', 1.5, 1.5, flat('#f0eeea', (noise(3, 14, 31), .07), (wide, .06), (grain, .03)))
cell('water', 4, 4, flat('#27382f', (noise(3, 16, 32), .22), (wide, .10)), None, .9)
r = np.random.default_rng(33); jt = np.zeros((S, S)); 
for _ in range(2600): a = r.normal(256, 60 + 90 * r.random()); b = r.random() * S; cv2.line(jt, (int(a), int(b)), (int(a + (a - 256) * .06), int(b + r.uniform(8, 34))), 1., 1, cv2.LINE_AA)
cell('spray', 1, 2, flat('#f4f7f8', (grain, .04)), jt * np.clip(1.2 - np.abs(x - 256) / 230, 0, 1))
def ribs(d, k, im): d.rectangle([0, 0, S * k, S * k], fill='#dadad6'); [d.rectangle([0, a * k, S * k, (a + 5) * k], fill='#77776f') for a in (0, 128, 256, 384)]; [d.rectangle([a * k, 0, (a + 5) * k, S * k], fill='#77776f') for a in (0, 256)]
cell('panels', 2.4, 2.4, draw('#ffffff', ribs) * (1 + .04 * wide + .03 * grain)[..., None], None, .22)
def rag(d, k):
    r = np.random.default_rng(8)
    for _ in range(420): a, b = r.random(2) * 512; l = r.uniform(16, 40); t = r.random() * 6.28; c, s = np.cos(t) * l, np.sin(t) * l; d.polygon([(a * k, b * k), ((a + c - s * .28) * k, (b + s + c * .28) * k), ((a + 2 * c) * k, (b + 2 * s) * k), ((a + c + s * .28) * k, (b + s - c * .28) * k)], fill=255)
cell('sprays', 1, 1, leafy(['#5f8a3a', '#78a048', '#4d7230', '#8fb255'], 900, 24, 50, 25, '#33501f', .4), mask(rag, 2))
def curtain(d, k, im): d.rectangle([0, 0, S * k, S * k], fill='#26323a'); [d.rectangle([a * k, 0, (a + 9) * k, S * k], fill='#e4e2da') for a in (0, 128, 256, 384)]; [d.rectangle([0, a * k, S * k, (a + b) * k], fill=c) for a, b, c in ((0, 8, '#e4e2da'), (150, 6, '#e4e2da'), (380, 132, '#5d6a70'))]
cell('curtain', 4.8, 3.6, draw('#ffffff', curtain), None, .7)
def mixed():      # leaves over leaves, a head of petals here and there: orange, yellow, red, a few white
    a = leafy(['#4f7331', '#5f8a3a', '#456629', '#6f9945'], 1500, 14, 30, 41, '#22330f', .42).astype(np.float32); r = np.random.default_rng(42); T = [col(c) for c in ('#e08a1e', '#e9a82a', '#f0cf4a', '#d8472f', '#e6bf34', '#f1e6d0', '#c23a5e')]
    for k in range(430):
        q = r.random(2) * S; l = r.uniform(7, 13); c = T[int(min(6, r.exponential(1.9)))] * r.uniform(.7, 1.05)
        for dx in (-S, 0, S):
            for dz in (-S, 0, S): cv2.ellipse(a, ((q[0] + dx, q[1] + dz), (2 * l, 1.7 * l), float(r.random() * 180) if dx == dz == 0 else 30.), tuple(float(v) for v in c), -1, cv2.LINE_AA); cv2.circle(a, (int(q[0] + dx), int(q[1] + dz)), max(2, int(l * .35)), tuple(float(v * .6) for v in c), -1, cv2.LINE_AA)
    return a.astype(float)
cell('flowers', .9, .9, mixed())
coach([(0, .64, '#2a5c9a'), (.64, .76, '#efece2'), (.76, 1, '#b22a2c')], '#c9ccc9', '#1d2629', 'coach13')          # blue, a white band, red below: the trains of July 2013
# a track from above, 2.4 m along it and 2.4 across: broken stone, a sleeper every sixty centimetres, dark with oil between the rails
def stones(seed, n=2600):
    r = np.random.default_rng(seed); im = Image.new('RGB', (S * 2, S * 2), '#4b463f'); d = ImageDraw.Draw(im)
    for _ in range(n): a, b = r.random(2) * S * 2; q = r.uniform(7, 17); g = int(r.uniform(96, 172)); e = [(a + np.cos(t + r.uniform(-.3, .3)) * q * r.uniform(.7, 1.1), b + np.sin(t) * q * r.uniform(.6, 1)) for t in np.linspace(0, 6.28, 7)[:-1]]; [d.polygon([(u + sx, v_ + sy) for u, v_ in e], fill=(g, int(g * .95), int(g * .88))) for sx in (-S * 2, 0, S * 2) for sy in (0,) if -40 < a + sx < S * 2 + 40]
    a = cv2.resize(np.asarray(im), (S, S), interpolation=cv2.INTER_AREA) / 255.; return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
st = stones(51); across = (y / S - .5) * 2.4; bar = ((x / S * 4) % 1); sl = (np.abs(bar - .5) < .19) & (np.abs(across) < .96); edge_ = (np.abs(bar - .5) > .15) & sl; tr = over(st, '#8a8479', sl.astype(float)); tr = np.where(sl[..., None], tr * (1 + .10 * mid + .10 * grain)[..., None], tr); tr = np.where(edge_[..., None], tr * .62, tr)
cell('track', 2.4, 2.4, over(tr, '#2a241d', np.exp(-(across / .33) ** 2) * (.42 + .12 * mid) + np.exp(-((np.abs(across) - .5) / .08) ** 2) * .35), None, .02); cell('ballast', 2.4, 2.4, over(st, '#5d5243', np.clip(.18 + .2 * mid, 0, .5)))
# plaster with a groove at every half metre, as the station's wings and their end houses have
gv = np.abs(((y / S * 8) % 1) - .5) * 2; cell('rustic', 4, 4, over(flat('#f0ece0', (grain, .05), (mid, .05), (wide, .06)), '#6b6250', np.clip((gv - .90) * 9, 0, 1) * .62 + np.clip(streak * .5 - .62, 0, 1) * .4))
tl = ((x // (S / 2)).astype(int) * 3 + (y // (S / 2)).astype(int) * 5) % 7; ln_ = (x % (S / 2) < 3) | (y % (S / 2) < 3); cell('tiles', 1.2, 1.2, over(np.where((tl == 0)[..., None], col('#8fb0a0'), col('#e6e4da')) * (1 + .03 * grain + .04 * wide)[..., None], '#8f8a7e', ln_ * .7), None, .3)
# the wall by the park's main gate: blocks of cement, each a square hopper with a hole at its bottom, so that one side of it is always in the shade; three by three
def hopper(d, k, im):
    d.rectangle([0, 0, S * k, S * k], fill='#b3a894'); n = 3; w = 512 / n
    for i in range(n):
        for j_ in range(n):
            a, b = i * w, j_ * w; o = [(a + 13, b + 13), (a + w - 13, b + 13), (a + w - 13, b + w - 13), (a + 13, b + w - 13)]; q = [(a + 62, b + 62), (a + w - 62, b + 62), (a + w - 62, b + w - 62), (a + 62, b + w - 62)]
            for e, c in ((0, '#4d453a'), (1, '#a39782'), (2, '#cdc2ab'), (3, '#665c4e')): d.polygon([tuple(v * k for v in p_) for p_ in (o[e], o[(e + 1) % 4], q[(e + 1) % 4], q[e])], fill=c)
            d.rectangle([(a + 62) * k, (b + 62) * k, (a + w - 62) * k, (b + w - 62) * k], fill='#1b1814')
cell('khoi', 1.2, 1.2, over(draw('#ffffff', hopper) * (1 + .07 * mid + .06 * wide + .05 * grain)[..., None], '#4b4438', np.clip(streak * .5 - .45, 0, 1) * .5))
# flowers that take the tone they are given: heads of petals close together, dark leaves between them
def heads():
    a = (np.ones((S, S, 3)) * col('#3a4030')).astype(np.float32); r = np.random.default_rng(61)
    for k in range(1500):
        q = r.random(2) * S; l = r.uniform(11, 21); g = r.uniform(.55, 1.) * (.62 + .45 * k / 1500)
        for dx in (-S, 0, S):
            for dz in (-S, 0, S):
                c = (q[0] + dx, q[1] + dz)
                if -30 < c[0] < S + 30 and -30 < c[1] < S + 30:
                    leaf = k % 5 == 0; cv2.ellipse(a, (c, (l * (1.5 if leaf else 1), l * (.6 if leaf else .9)), float(r.random() * 180)), tuple(float(v) for v in (col('#6f7a58') * g if leaf else np.ones(3) * .92 * g)), -1, cv2.LINE_AA)
                    if not leaf: cv2.circle(a, (int(c[0]), int(c[1])), max(2, int(l * .16)), tuple(float(v) for v in np.ones(3) * .42 * g), -1, cv2.LINE_AA)
    return a.astype(float)
cell('hoa', .9, .9, heads())
# a wide window with ochre curtains drawn behind it
def drapes(d, k, im):
    d.rectangle([0, 0, S * k, S * k], fill='#c9cbc6'); r = np.random.default_rng(62)
    for a in (0, 1):
        x0 = 14 + a * 250; d.rectangle([x0 * k, 14 * k, (x0 + 234) * k, 498 * k], fill='#1e2623')
        for (l, w_) in ((0, 92 + 30 * a), (150 + 18 * a, 84 - 18 * a)):
            for q in range(int(w_ // 9)): v = r.uniform(.62, 1.05); d.rectangle([(x0 + l + q * 9) * k, 18 * k, (x0 + l + q * 9 + 9) * k, 494 * k], fill=(int(178 * v), int(132 * v), int(62 * v)))
        d.rectangle([(x0 + 114) * k, 14 * k, (x0 + 120) * k, 498 * k], fill='#c9cbc6')
cell('rem', 2.0, 1.5, draw('#ffffff', drapes), None, .35)
# the edge of the lake since its works: flat stones of every size bedded in cement, a red one here and there; the slope of cement below, weed where the water stands
r = np.random.default_rng(71); m_ = 66; Q = r.random((m_, 2)) * S; b1 = np.full((S, S), 1e9); b2 = b1.copy(); ow = np.zeros((S, S), int)
for i, (a, c) in enumerate(Q):
    for dx in (-S, 0, S):
        for dz in (-S, 0, S): dd = np.maximum(np.abs(x - a - dx) * .9 + .35 * np.abs(y - c - dz), np.abs(y - c - dz) * 1.05); m = dd < b1; b2 = np.where(m, b1, np.minimum(b2, dd)); ow = np.where(m, i, ow); b1 = np.where(m, dd, b1)
T_ = np.array([col(c) for c in ('#8e908f', '#9b9a94', '#84857f', '#a39a89', '#8f8c86', '#858a8e', '#8a4b42')])[np.where(r.random(m_) < .07, 6, r.integers(6, size=m_))] * (1 + r.normal(0, .08, (m_, 1)))
cell('dagep', 2.4, 2.4, over(T_[ow] * (1 + .10 * mid + .10 * grain)[..., None], np.ones((S, S, 3)) * col('#aaa598') * (1 + .08 * grain)[..., None], np.clip((9 - (b2 - b1)) / 4, 0, 1)))
sl = flat('#aca698', (grain, .08), (fine, .05), (mid, .06), (wide, .07)) * (1 - .45 * np.clip((2 - np.minimum(x % 256, 256 - x % 256)) / 2, 0, 1))[..., None]; low = np.clip((y / S - .50 + .05 * mid) / .16, 0, 1); sl = over(sl, np.ones((S, S, 3)) * col('#5d5f45') * (1 + .16 * fine)[..., None], low * .85); cell('doc', 3.0, 2.2, over(sl, np.ones((S, S, 3)) * col('#5a5646'), np.clip(streak * .5 - .5, 0, 1) * .45))
# a length of the parapet of the bridge to the island (his picture of 17/2/2013): under the rail two long six-sided openings, under them a plate with a lattice in its middle and a slot to either side
def parapet(hole):
    k = 3; W_, H_ = 1.75, .86; im = Image.new('L', (S * k, S * k), 255); d = ImageDraw.Draw(im); px = lambda a, b: (a / W_ * S * k, (1 - b / H_) * S * k)
    for a0, a1 in ((.10, .84), (.91, 1.65)): d.polygon([px(a0, .625), px(a0 + .13, .73), px(a1 - .13, .73), px(a1, .625), px(a1 - .13, .52), px(a0 + .13, .52)], fill=0)
    for a in (.13, 1.545): d.rounded_rectangle([*px(a, .42), *px(a + .075, .10)], radius=.02 / W_ * S * k, fill=0)
    if hole:
        for i in range(6):
            for j in range(3):
                for f, g_ in ((0, 0), (.5, .5)):
                    a, b = .60 + (i + f + .25) * .102, .115 + (j + g_ + .25) * .112
                    if a < 1.17 and b < .40: d.polygon([px(a - .037, b), px(a, b + .044), px(a + .037, b), px(a, b - .044)], fill=0)
    else: d.rectangle([*px(.565, .435), *px(1.185, .075)], outline=90, width=2 * k)
    return np.asarray(im.resize((S, S), Image.LANCZOS), float) / 255
pm = parapet(True); fr = parapet(False); body = flat('#e6dfc4', (grain, .05), (fine, .04), (wide, .05)); body = over(body, np.ones((S, S, 3)) * col('#8c8468'), np.clip(streak * .5 - .55, 0, 1) * .5 + .30 * (np.abs(fr - .35) < .3)); cell('lancan', 1.75, .86, body, pm)
n = len(CELLS); per = 8; rows = -(-n // per); sh = np.zeros((rows * S, per * S, 3), np.uint8); ct = np.full((rows * S, per * S), 255, np.uint8)
for i, (a, c) in enumerate(CELLS): r_, q = divmod(i, per); sh[r_ * S:(r_ + 1) * S, q * S:(q + 1) * S] = a.astype(np.uint8); ct[r_ * S:(r_ + 1) * S, q * S:(q + 1) * S] = c.astype(np.uint8)
D = '../../world/khu/'; Image.fromarray(sh).save(D + 'stuff.webp', quality=74, method=6); Image.fromarray(ct).save(D + 'stuff-cut.webp', quality=60, method=6); json.dump({'cell': S, 'per': per, 'cells': META}, open(D + 'stuff.json', 'w'))
Image.fromarray(cv2.resize(np.where(ct[..., None] > 127, sh, 60), None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA)).save('/tmp/stuff.jpg', quality=86); print(n, 'cells', os.path.getsize(D + 'stuff.webp') // 1000, os.path.getsize(D + 'stuff-cut.webp') // 1000, 'kB', [m[0] for m in META])
