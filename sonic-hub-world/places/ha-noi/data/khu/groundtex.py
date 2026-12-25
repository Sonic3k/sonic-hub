"""python3 groundtex.py : what a quarter's own ground wears besides the city's sixteen (data/city/make/groundtex.py): twenty-four cells more of 512, four a row, each 3 m square and without an edge → ../../world/khu/ground.webp
16 mown lawn 17 the floor of a grove: earth, leaves, thin grass 18 pressed tiles of a pale grey, rounds of little setts on them (the walks of 2011) 19 red bricks, two by two crosswise 20 the park's old asphalt 21 cream slabs, a grey band every 3 m
22 pale stone of the lake walks 23 a station's old platform: slabs of cement 24 its new one: dark, smooth 25 a flower bed 26 mud and sand 27 a tennis court's green 28 pink and grey terrazzo 29 rough stone in mortar 30 old cement, mossy 31 a wall of concrete, water-marked
32 six-sided blocks of a pale grey (the garden before the park's fence, Trần Nhân Tông) 33 eight-sided blocks and small square ones between them, a brownish grey (the walk along Thiền Quang) 34 the same in a dull red with ochre squares (before the hotel) 35 low leaves that cover the ground (the medians, the beds round the trees)
36 the pale concrete the park's roads were laid with 37 six-sided blocks a foot and a quarter across, their corners worn round (the lake walks of 2010) 38 beige pressed tiles, a ring on each and bars between them (the terrace, the square by the little railway) 39 the tiles of 18 in a dusty red (the garden in the north-east)"""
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
C = np.zeros((24, S, S, 3)); G_ = [col(c) for c in ('#5e7a37', '#6f8a42', '#4d6a31', '#7d9450', '#8a9a55')]
b = flat('#465a2b', (fine, .2), (mid, .16), (wide, .12)).astype(np.float32).copy(); wrap(blade, 9000, 1, b, G_, 5, 15); C[0] = b
e = flat('#6a5842', (grain, .22), (mid, .16), (wide, .16)).astype(np.float32).copy(); wrap(blade, 2600, 2, e, [c * .8 for c in G_], 5, 13); wrap(leaf, 420, 3, e, [col(c) for c in ('#7d5c34', '#8f6d3c', '#5c4a2f', '#a07a3e', '#6e6a3a')], 7, 17); C[1] = e
# the walks of 2011 (his pictures of 1/7/2012): tiles of a foot and a quarter, each a quarter of a round of little setts, so that four make a whole one
def setts(tones, joint, seed, dirt=.10):
    w = S / 8; a, b = (x / w) % 2, (y / w) % 2; fx, fy = np.minimum(a, 2 - a), np.minimum(b, 2 - b); q = np.hypot(fx, fy); th = np.arctan2(fy, fx + 1e-6) / (np.pi / 2); ri = np.floor(q * 6).astype(int); n = np.maximum(1, np.round((ri + .5) * 1.36)); p = th * n + .5 * (ri % 2); k = np.floor(p).astype(int); d = np.minimum(np.abs(q * 6 - np.round(q * 6)) / 6 * w, np.abs(p - np.round(p)) / n * (np.pi / 2) * q * w); d = np.minimum(d, np.minimum(np.minimum((x / w) % 1, 1 - (x / w) % 1), np.minimum((y / w) % 1, 1 - (y / w) % 1)) * w)
    r = np.random.default_rng(seed); h = r.random((97, 89)); v = h[(ri * 13 + k * 7 + (x // w).astype(int) * 31) % 97, (ri * 5 + k * 17 + (y // w).astype(int) * 23) % 89]; t = np.array([col(c) for c in tones]); T = t[(v * len(tones)).astype(int)] * (1 + (v[..., None] * 7 % 1 - .5) * .14) * worn
    return over(over(T, np.ones((S, S, 3)) * col(joint) * (1 + .1 * grain)[..., None], np.clip((1.9 - d) / 1.2, 0, 1) * .85), np.ones((S, S, 3)) * col('#6f6455'), soil * dirt)
C[2] = setts(['#b9b1a4', '#b0a89b', '#c0b8ab', '#aaa296'], '#6c6459', 4)
# red bricks by twos, one pair along, the next across; the shade has greened them
w = S / 12; bi, bj = (x // (2 * w)).astype(int), (y // (2 * w)).astype(int); u, v = x % (2 * w), y % (2 * w); al = (bi + bj) % 2 == 0; s_, t_ = np.where(al, u, v), np.where(al, v, u); half = (t_ // w).astype(int); d = np.minimum(np.minimum(s_, 2 * w - s_), np.minimum(t_ % w, w - t_ % w)); r = np.random.default_rng(8); T = np.array([col(c) for c in ('#98604d', '#8d5647', '#a36c56', '#845142')])[r.integers(4, size=(6, 6, 2))] * (1 + r.normal(0, .09, (6, 6, 2, 1)))
b = T[bj % 6, bi % 6, half] * worn * (1 - .55 * np.clip((2.4 - d) / 2.4, 0, 1))[..., None]; C[3] = over(over(b, np.ones((S, S, 3)) * col('#56552f'), moss * .30), np.ones((S, S, 3)) * col('#6d5d48'), soil * .20)
a = flat('#76726a', (grain, .17), (fine, .08), (mid, .07), (wide, .10)); cr = np.clip(1 - np.abs(noise(2, 8, 41, 1.3)) * 30, 0, 1) * (noise(1, 4, 42) > .3); a = over(a * (1 - .45 * cr[..., None]), np.ones((S, S, 3)) * col('#5a563f'), moss * .22).astype(np.float32).copy(); wrap(leaf, 60, 43, a, [col(c) for c in ('#7d5c34', '#8f6d3c', '#6b6336')], 6, 13); C[4] = a
b, d = tiles(6, 6, ['#d6c8ab', '#d2c2a4', '#dacdb3'], 1.6, .035, seed=6, depth=.35); band = ((x < S / 12) | (x >= S - S / 12) | (y < S / 12) | (y >= S - S / 12)); q, _ = tiles(6, 6, ['#9a9a96', '#939390'], 1.6, .04, seed=7, depth=.35); C[5] = over(np.where(band[..., None], q, b), np.ones((S, S, 3)) * col('#6f6659'), soil * .14)
b, d = tiles(5, 8, ['#c9c5ba', '#c2beb2', '#cfcabd', '#bab5a8'], 1.8, .05, .5, seed=9, depth=.42); C[6] = over(b, np.ones((S, S, 3)) * col('#77705f'), soil * .16 + moss * .08)
# (pressed tiles of a foot each, bent lines on them that run on from one to the next: pictures of July 2013)
b, d = tiles(10, 10, ['#ad9a8d', '#a79486', '#b3a193', '#a08e82'], 1.6, .045, seed=10, depth=.5); tw = S / 10; fu, fv = (x % tw) / tw, (y % tw) / tw; flip = np.random.default_rng(23).integers(2, size=(10, 10))[(y // tw).astype(int) % 10, (x // tw).astype(int) % 10] == 1; fu = np.where(flip, 1 - fu, fu); rr = np.minimum(np.hypot(fu, fv), np.hypot(1 - fu, 1 - fv)); ln = sum(np.clip(1 - np.abs(rr - q) * tw / 1.5, 0, 1) for q in (.2, .4, .6, .8)); C[7] = over(over(b * (1 - .30 * ln[..., None]), np.ones((S, S, 3)) * col('#4f4a42'), np.clip(noise(2, 9, 52) - .8, 0, 1) * .45 + soil * .12), np.ones((S, S, 3)) * col('#54532f'), moss * .08)
C[8] = flat('#565759', (grain, .13), (fine, .06), (mid, .04), (wide, .05))
# a flower bed: leaves with blossoms thick on them, each sort in a patch of its own that runs into the next
b = flat('#2f4420', (fine, .25), (mid, .2)).astype(np.float32).copy(); wrap(leaf, 5200, 61, b, [col(c) for c in ('#45622b', '#547338', '#3b5524', '#5f7f3d')], 6, 13, .45); zone = noise(1, 5, 63, .6); zone2 = noise(2, 6, 64, .6); r = np.random.default_rng(62)
SORTS = [[col(c) for c in q] for q in (('#c4931c', '#d2a528', '#b98216'), ('#ab2c20', '#bd3a2a', '#94241b'), ('#c26a1c', '#cf7a26', '#b25c17'), ('#7d3a78', '#8f4a88', '#6b2f68'))]
for _ in range(5400):
    p = r.random(2) * S; i, j = int(p[1]), int(p[0]); k = (0 if zone[i, j] > .35 else 1 if zone[i, j] < -.45 else 2 if zone2[i, j] > .1 else 3 if zone2[i, j] < -1.0 else -1)
    if k < 0: continue
    c = SORTS[k][r.integers(3)] * r.uniform(.50, .92); a = r.uniform(3.0, 5.2)
    for dx in (-S, 0, S):
        for dz in (-S, 0, S):
            q = (p[0] + dx, p[1] + dz)
            if -12 < q[0] < S + 12 and -12 < q[1] < S + 12: cv2.circle(b, (int(q[0] * 8), int(q[1] * 8)), int(a * 8), tuple(float(v) for v in c), -1, cv2.LINE_AA, 3); cv2.circle(b, (int((q[0] - a * .2) * 8), int((q[1] - a * .2) * 8)), int(a * 4), tuple(float(v) for v in np.clip(c * 1.35, 0, 1)), -1, cv2.LINE_AA, 3)
C[9] = b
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
# the walks of Trần Nhân Tông, as its pictures of 2017 have them seen from quite near: hexagons a hand and a half across; octagons with a small square in every gap
def cells(P, k=1.):
    """whose is each spot: strewn or set points, without an edge → (number of the nearest, how much farther the second)"""
    best = np.full((S, S), 1e9); sec = best.copy(); who = np.zeros((S, S), int)
    for i, (a, c) in enumerate(P):
        for dx in (-S, 0, S):
            for dz in (-S, 0, S):
                if not (-60 < a + dx < S + 60 and -60 < c + dz < S + 60): continue
                d = np.hypot(x - a - dx, (y - c - dz) * k); m = d < best; sec = np.where(m, best, np.minimum(sec, d)); who = np.where(m, i, who); best = np.where(m, d, best)
    return who, sec - best
def six(tones, seed, nx=15, ny=18):
    r = np.random.default_rng(seed); w, e = cells([((i + .5 * (j % 2)) * S / nx, (j + .5) * S / ny) for j in range(ny) for i in range(nx)], ny / nx * .866); t = np.array([col(c) for c in tones])[r.integers(len(tones), size=nx * ny)] * (1 + r.normal(0, .05, (nx * ny, 1))); return over(t[w] * worn * (1 - .42 * np.clip((3.2 - e) / 3.2, 0, 1))[..., None], np.ones((S, S, 3)) * col('#6d665c'), soil * .2)
def eight(tones, dots, seed, n=12):
    r = np.random.default_rng(seed); w = S / n; bi, bj = (x // w).astype(int), (y // w).astype(int); u, v = x % w, y % w; ci, cj = np.round(x / w).astype(int) % n, np.round(y / w).astype(int) % n; k = np.minimum(u, w - u) + np.minimum(v, w - v); a = w * .30
    t = np.array([col(c) for c in tones])[r.integers(len(tones), size=(n, n))] * (1 + r.normal(0, .06, (n, n, 1))); q = np.array([col(c) for c in dots])[r.integers(len(dots), size=(n, n))] * (1 + r.normal(0, .06, (n, n, 1))); dot = k < a; d = np.where(dot, a - k, np.minimum(k - a, np.minimum(np.minimum(u, w - u), np.minimum(v, w - v)) * 1.4))
    return over(np.where(dot[..., None], q[cj, ci], t[bj, bi]) * worn * (1 - .42 * np.clip((2.4 - d) / 2.4, 0, 1))[..., None], np.ones((S, S, 3)) * col('#6a5f50'), soil * .22)
C[16] = six(['#9a9087', '#948a81', '#a2978d', '#8e857c', '#9d8a85'], 101); C[17] = eight(['#8c7d71', '#84766b', '#95877a', '#7f7167', '#87726c'], ['#7a6e63', '#857a6c'], 102); C[18] = eight(['#9a7f78', '#91766f', '#a48a82', '#8c726c'], ['#aea284', '#a39878'], 103)
b = flat('#33431f', (fine, .30), (mid, .26), (wide, .16)).astype(np.float32).copy(); wrap(leaf, 9500, 104, b, [col(c) for c in ('#435b29', '#4d672e', '#3a5325', '#587236', '#4a6231', '#66763f')], 5, 11, .5); wrap(blade, 1500, 106, b, [c * .85 for c in G_], 5, 11); wrap(leaf, 90, 105, b, [col(c) for c in ('#94803a', '#7d6038')], 6, 12); b = over(b, np.ones((S, S, 3)) * col('#5b4a34'), np.clip(noise(3, 14, 107) - 1.15, 0, 1) * .8); C[19] = b
# the park's roads since its works: concrete, trowelled, rained on
a = flat('#b3aa9a', (grain, .09), (fine, .05), (mid, .05), (wide, .07)); cr = np.clip(1 - np.abs(noise(2, 7, 141, 1.3)) * 60, 0, 1) * (noise(1, 4, 142) > .9); a = over(a * (1 - .35 * cr[..., None]), np.ones((S, S, 3)) * col('#7d7360'), np.clip(noise(2, 9, 143) - .7, 0, 1) * .35 + moss * .06).astype(np.float32).copy(); wrap(leaf, 46, 144, a, [col(c) for c in ('#8f6d3c', '#7d5c34', '#a07a3e', '#6b6336')], 5, 11); C[20] = a
r = np.random.default_rng(145); nx, ny = 8, 10; w, e = cells([((i + .5 * (j % 2)) * S / nx + r.normal(0, 1.2), (j + .5) * S / ny + r.normal(0, 1.2)) for j in range(ny) for i in range(nx)], ny / nx * .866); t = np.array([col(c) for c in ('#948a86', '#8c827f', '#9d938e', '#867d7b', '#988b85')])[r.integers(5, size=nx * ny)] * (1 + r.normal(0, .05, (nx * ny, 1))); C[21] = over(over(t[w] * worn * (1 + .05 * noise(40, 200, 146, .3))[..., None], np.ones((S, S, 3)) * col('#4f4a3f'), np.clip((9 - e) / 5, 0, 1) * .85), np.ones((S, S, 3)) * col('#55593a'), np.clip((11 - e) / 6, 0, 1) * moss * .9)
# (pressed tiles again: a ring of two lines on each, bars of three lines from ring to ring: 25/10/2009, 22/4/2012)
b, d = tiles(8, 8, ['#b4a997', '#aea28f', '#baaf9d', '#a99e8c'], 1.5, .035, seed=147, depth=.45); w = S / 8; a_, b_ = np.abs((x / w) % 1 - .5), np.abs((y / w) % 1 - .5); q = np.hypot(a_, b_); near = np.minimum(np.abs(q - .375), np.abs(q - .275))
for u, v in ((a_, b_), (b_, a_)): bar = np.minimum(np.where(u > .19, np.minimum(np.abs(v - .085), v), 9), np.where((v < .085) & (u < .5), np.abs(u - .19), 9)); near = np.minimum(near, bar)
C[22] = over(over(b, np.ones((S, S, 3)) * col('#5d5344'), np.clip((1.5 - near * w) / 1.1, 0, 1) * .62), np.ones((S, S, 3)) * col('#8f8069'), soil * .16)
C[23] = setts(['#cfa99c', '#c69f92', '#d6b3a6', '#c1988b'], '#96685d', 149, .07)
sh = np.zeros((6 * S, 4 * S, 3), np.uint8)
for i in range(24): r, c = divmod(i, 4); sh[r * S:(r + 1) * S, c * S:(c + 1) * S] = (np.clip(enc(np.clip(C[i], 0, 1)), 0, 1) * 255 + .5).astype(np.uint8)
os.makedirs('../../world/khu', exist_ok=True); Image.fromarray(sh).save('../../world/khu/ground.webp', quality=72, method=6); Image.fromarray(cv2.resize(sh, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)).save('/tmp/kground.jpg', quality=88); print(os.path.getsize('../../world/khu/ground.webp') // 1000, 'kB')
