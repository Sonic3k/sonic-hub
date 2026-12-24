"""python3 groundtex.py : what a quarter's own ground wears besides the city's sixteen (data/city/make/groundtex.py): sixteen cells more of 512, four a row, each 3 m square and without an edge → ../../world/khu/ground.webp
16 mown lawn 17 the floor of a grove: earth, leaves, thin grass 18 pale interlocking blocks (the walks of 2011) 19 red bricks, two by two crosswise 20 the park's old asphalt 21 cream slabs, a grey band every 3 m
22 pale stone of the lake walks 23 a station's old platform: slabs of cement 24 its new one: dark, smooth 25 a flower bed 26 mud and sand 27 a tennis court's green 28 pink and grey terrazzo 29 rough stone in mortar 30 old cement, mossy 31 a wall of concrete, water-marked"""
import os, numpy as np, cv2; from PIL import Image
S = 512; g = np.random.default_rng(23); enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055); y, x = np.mgrid[0:S, 0:S]
def noise(lo, hi, seed, p=1.):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); b, a = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(a, b); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
def col(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def flat(h, *layers): a = np.ones((S, S, 1)) * col(h); m = 1 + sum(n[..., None] * k for n, k in layers); return a * np.clip(m, .2, 2.2)
def over(a, b, m): m = np.clip(m, 0, 1)[..., None]; return a * (1 - m) + b * m
def wrap(draw, n, seed, *a):
    """so many little things strewn over the cell, those at its edge coming in again on the other side"""
    r = np.random.default_rng(seed)
    for _ in range(n): draw(r, r.random(2) * S, *a)
def leaf(r, p, C, tones, lo, hi, round_=.45):
    l = r.uniform(lo, hi); an = r.random() * 180; c = tones[r.integers(len(tones))] * r.uniform(.7, 1.25)
    for dx in (-S, 0, S):
        for dz in (-S, 0, S):
            q = (p[0] + dx, p[1] + dz)
            if -30 < q[0] < S + 30 and -30 < q[1] < S + 30: cv2.ellipse(C, ((q[0], q[1]), (l, l * round_), an), tuple(float(v) for v in c), -1, cv2.LINE_AA)
def blade(r, p, C, tones, lo, hi):
    l = r.uniform(lo, hi); an = r.random() * 6.283; c = tones[r.integers(len(tones))] * r.uniform(.65, 1.35); d = np.array([np.cos(an), np.sin(an)]) * l
    for dx in (-S, 0, S):
        for dz in (-S, 0, S):
            q = p + (dx, dz)
            if -30 < q[0] < S + 30 and -30 < q[1] < S + 30: cv2.line(C, tuple(int(v * 8) for v in q), tuple(int(v * 8) for v in q + d), tuple(float(v) for v in c), 1, cv2.LINE_AA, 3)
grain = noise(60, 256, 1, .2); fine = noise(20, 90, 2, .6); mid = noise(5, 24, 3); wide = noise(1, 5, 4); worn = (1 + .10 * grain + .06 * mid + .09 * wide)[..., None]; soil = np.clip(.5 + .5 * mid + .35 * wide, 0, 1); moss = np.clip(noise(3, 20, 77) * .8 - .35 + .4 * wide, 0, 1)
def tiles(nx, ny, tones, joint, jitter=.08, shift=0., seed=5, depth=.5):
    """slabs of S/nx by S/ny, each row pushed by so much: (their colours, their joints as a mask)"""
    r = np.random.default_rng(seed); w, h = S / nx, S / ny; bj = (y // h).astype(int) % ny; q = x / w + shift * (bj % 2); bi = np.floor(q).astype(int) % nx; u, v = (q % 1) * w, y % h; t = np.array([col(c) for c in tones]); T = t[r.integers(len(t), size=(ny, nx))] * (1 + r.normal(0, jitter, (ny, nx, 1))); d = np.minimum(np.minimum(u, w - u), np.minimum(v, h - v)); return T[bj, bi] * worn * (1 - depth * np.clip((joint - d) / joint, 0, 1))[..., None], d
C = np.zeros((16, S, S, 3)); G_ = [col(c) for c in ('#5e7a37', '#6f8a42', '#4d6a31', '#7d9450', '#8a9a55')]
b = flat('#465a2b', (fine, .2), (mid, .16), (wide, .12)).astype(np.float32).copy(); wrap(blade, 9000, 1, b, G_, 5, 15); C[0] = b
e = flat('#6a5842', (grain, .22), (mid, .16), (wide, .16)).astype(np.float32).copy(); wrap(blade, 2600, 2, e, [c * .8 for c in G_], 5, 13); wrap(leaf, 420, 3, e, [col(c) for c in ('#7d5c34', '#8f6d3c', '#5c4a2f', '#a07a3e', '#6e6a3a')], 7, 17); C[1] = e
# the pale walks: blocks that lock into each other, wavy along one side
def lock(tones, seed, jitter):
    n = 15; h = S / n; w = S / 8; r = np.random.default_rng(seed); wav = np.sin(x / w * 2 * np.pi * 2) * 3.0; row = np.floor((y + wav) / h).astype(int) % n; q = x / w + .5 * (row % 2) + np.sin(y / h * 2 * np.pi) * .035; bi = np.floor(q).astype(int) % 8; fy = ((y + wav) / h) % 1 * h; fx = (q % 1) * w; d = np.minimum(np.minimum(fx, w - fx), np.minimum(fy, h - fy)); t = np.array([col(c) for c in tones]); T = t[r.integers(len(t), size=(n, 8))] * (1 + r.normal(0, jitter, (n, 8, 1))); return T[row, bi] * worn * (1 - .5 * np.clip((2.2 - d) / 2.2, 0, 1))[..., None]
C[2] = over(lock(['#c9b59b', '#c4ae92', '#cdbba3', '#c2a58c'], 4, .06), np.ones((S, S, 3)) * col('#7d6d58'), soil * .16)
# red bricks by twos, one pair along, the next across; the shade has greened them
w = S / 12; bi, bj = (x // (2 * w)).astype(int), (y // (2 * w)).astype(int); u, v = x % (2 * w), y % (2 * w); al = (bi + bj) % 2 == 0; s_, t_ = np.where(al, u, v), np.where(al, v, u); half = (t_ // w).astype(int); d = np.minimum(np.minimum(s_, 2 * w - s_), np.minimum(t_ % w, w - t_ % w)); r = np.random.default_rng(8); T = np.array([col(c) for c in ('#98604d', '#8d5647', '#a36c56', '#845142')])[r.integers(4, size=(6, 6, 2))] * (1 + r.normal(0, .09, (6, 6, 2, 1)))
b = T[bj % 6, bi % 6, half] * worn * (1 - .55 * np.clip((2.4 - d) / 2.4, 0, 1))[..., None]; C[3] = over(over(b, np.ones((S, S, 3)) * col('#56552f'), moss * .30), np.ones((S, S, 3)) * col('#6d5d48'), soil * .20)
a = flat('#76726a', (grain, .17), (fine, .08), (mid, .07), (wide, .10)); cr = np.clip(1 - np.abs(noise(2, 8, 41, 1.3)) * 30, 0, 1) * (noise(1, 4, 42) > .3); a = over(a * (1 - .45 * cr[..., None]), np.ones((S, S, 3)) * col('#5a563f'), moss * .22).astype(np.float32).copy(); wrap(leaf, 60, 43, a, [col(c) for c in ('#7d5c34', '#8f6d3c', '#6b6336')], 6, 13); C[4] = a
b, d = tiles(6, 6, ['#d6c8ab', '#d2c2a4', '#dacdb3'], 1.6, .035, seed=6, depth=.35); band = ((x < S / 12) | (x >= S - S / 12) | (y < S / 12) | (y >= S - S / 12)); q, _ = tiles(6, 6, ['#9a9a96', '#939390'], 1.6, .04, seed=7, depth=.35); C[5] = over(np.where(band[..., None], q, b), np.ones((S, S, 3)) * col('#6f6659'), soil * .14)
b, d = tiles(5, 8, ['#c9c5ba', '#c2beb2', '#cfcabd', '#bab5a8'], 1.8, .05, .5, seed=9, depth=.42); C[6] = over(b, np.ones((S, S, 3)) * col('#77705f'), soil * .16 + moss * .08)
# (pressed tiles of a foot each, bent lines on them that run on from one to the next: pictures of July 2013)
b, d = tiles(10, 10, ['#ad9a8d', '#a79486', '#b3a193', '#a08e82'], 1.6, .045, seed=10, depth=.5); tw = S / 10; fu, fv = (x % tw) / tw, (y % tw) / tw; flip = np.random.default_rng(23).integers(2, size=(10, 10))[(y // tw).astype(int) % 10, (x // tw).astype(int) % 10] == 1; fu = np.where(flip, 1 - fu, fu); rr = np.minimum(np.hypot(fu, fv), np.hypot(1 - fu, 1 - fv)); ln = sum(np.clip(1 - np.abs(rr - q) * tw / 1.5, 0, 1) for q in (.2, .4, .6, .8)); C[7] = over(over(b * (1 - .30 * ln[..., None]), np.ones((S, S, 3)) * col('#4f4a42'), np.clip(noise(2, 9, 52) - .8, 0, 1) * .45 + soil * .12), np.ones((S, S, 3)) * col('#54532f'), moss * .08)
C[8] = flat('#565759', (grain, .13), (fine, .06), (mid, .04), (wide, .05))
b = flat('#3f5427', (fine, .25), (mid, .2)).astype(np.float32).copy(); wrap(blade, 2500, 61, b, G_, 6, 14); wrap(leaf, 900, 62, b, [col('#d9a92c'), col('#e3bc3b'), col('#c84a2e'), col('#b8322b'), col('#8b3f7a'), col('#ddd3c4')], 6, 12, .85); C[9] = b
b = flat('#8f7a5b', (grain, .15), (mid, .16), (wide, .16)); tr = np.clip(1 - np.abs(((x + 14 * noise(1, 3, 71)) % 170) - 85) / 16, 0, 1) * .3; C[10] = over(b * (1 - .4 * tr[..., None]), np.ones((S, S, 3)) * col('#5e5442'), np.clip(noise(2, 9, 72) - .5, 0, 1) * .8)
C[11] = flat('#4c6b4a', (grain, .07), (mid, .05), (wide, .07)); 
b, d = tiles(8, 8, ['#b9a79c', '#a9a49d', '#b39c92', '#aba59b'], 1.6, .05, seed=12, depth=.4); sp = noise(90, 256, 81, .1); C[12] = over(b * (1 + .12 * sp[..., None]), np.ones((S, S, 3)) * col('#6f6659'), soil * .18)
# rough stone in mortar: cells round strewn points
r = np.random.default_rng(14); n = 46; P = r.random((n, 2)) * S; best = np.full((S, S), 1e9); sec = best.copy(); who = np.zeros((S, S), int)
for i, (a, c) in enumerate(P):
    for dx in (-S, 0, S):
        for dz in (-S, 0, S): dd = np.hypot((x - a - dx) * .8, y - c - dz); m = dd < best; sec = np.where(m, best, np.minimum(sec, dd)); who = np.where(m, i, who); best = np.where(m, dd, best)
T = np.array([col(c) for c in ('#8a867c', '#7b776d', '#969085', '#6f6b62', '#857a69')])[r.integers(5, size=n)] * (1 + r.normal(0, .1, (n, 1))); jm = np.clip((7 - (sec - best)) / 4, 0, 1); C[13] = over(over(T[who] * (1 + .18 * mid + .12 * grain)[..., None], np.ones((S, S, 3)) * col('#a29b8b') * (1 + .1 * grain)[..., None], jm), np.ones((S, S, 3)) * col('#454a2c'), moss * .45)
C[14] = over(flat('#a19b8d', (grain, .12), (fine, .07), (mid, .08), (wide, .10)), np.ones((S, S, 3)) * col('#4c5131'), moss * .5); C[15] = over(flat('#b7b1a4', (grain, .08), (mid, .06), (wide, .08)) * (1 - .4 * np.clip((2 - np.minimum(x % 256, 256 - x % 256)) / 2, 0, 1))[..., None], np.ones((S, S, 3)) * col('#5b5a49'), np.clip(noise(1, 12, 91) * .5 - .1, 0, 1) * .5)
sh = np.zeros((4 * S, 4 * S, 3), np.uint8)
for i in range(16): r, c = divmod(i, 4); sh[r * S:(r + 1) * S, c * S:(c + 1) * S] = (np.clip(enc(np.clip(C[i], 0, 1)), 0, 1) * 255 + .5).astype(np.uint8)
os.makedirs('../../world/khu', exist_ok=True); Image.fromarray(sh).save('../../world/khu/ground.webp', quality=72, method=6); Image.fromarray(cv2.resize(sh, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)).save('/tmp/kground.jpg', quality=88); print(os.path.getsize('../../world/khu/ground.webp') // 1000, 'kB')
