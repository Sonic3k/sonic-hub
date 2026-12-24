"""python3 groundtex.py : what the city's ground wears, 16 cells of 512 (4 a row), each 3 m square and without an edge → ../kit/ground.webp
0 roadway 1 walk 2 alley 3 median 4 – 5 green 6 square 7 rails' bed 8 yards 9 kerb 10 painted line 11 a wide unevenness (37 m)
12 … 15 other walks, a street its own (tiles.py: PAVE): six-sided blocks of cement, interlocking zigzag blocks, grey ribbed squares, dark red clay tiles"""
import numpy as np, cv2; from PIL import Image
S = 512; g = np.random.default_rng(11); enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055)
def noise(lo, hi, seed, p=1.):
    """noise whose waves are lo … hi to the cell's width, without an edge; mean 0, about 1 wide"""
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); y, x = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(x, y); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
def col(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def flat(h, *layers): a = np.ones((S, S, 1)) * col(h); m = 1 + sum(n[..., None] * k for n, k in layers); return a * np.clip(m, .2, 2.2)
grain = noise(60, 256, 1, .2); fine = noise(20, 90, 2, .6); mid = noise(5, 24, 3); wide = noise(1, 5, 4); spots = lambda seed, t, lo=14, hi=60: np.clip((noise(lo, hi, seed, .8) - t) * 3, 0, 1)
C = np.zeros((16, S, S, 3))
# the roadway: grey asphalt, its stones showing, tar in old cracks, a mended square
a = flat('#5f5e5c', (grain, .16), (fine, .08), (mid, .06), (wide, .05)); crack = np.clip(1 - np.abs(noise(2, 9, 21, 1.4)) * 26, 0, 1) * (noise(1, 4, 22) > .55); a *= 1 - .5 * crack[..., None]; C[0] = a
# the walk: square blocks of 30 cm, red and pale by turns as the city laid them, four grooves to a block, worn and dirty
n = 10; w = S / n; y, x = np.mgrid[0:S, 0:S]; bi, bj = (x // w).astype(int), (y // w).astype(int); u, v = (x % w) / w, (y % w) / w; tone = g.normal(0, .09, (n, n))[bj, bi]; red = ((bi + bj) % 2 == 0); k = np.where(red[..., None], col('#a8705f'), col('#b9ab93')) * (1 + tone[..., None]); gr = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); joint = np.clip((.035 - gr) / .02, 0, 1); q = np.abs(((u + v) * 4) % 1 - .5) * 2; groove = np.clip((.22 - (1 - q)) / .1, 0, 1) * (gr > .10); k = k * (1 - .5 * joint[..., None]) * (1 - .22 * groove[..., None]) * (1 + .10 * grain + .08 * mid + .10 * wide)[..., None]; dirt = np.clip(.5 + .5 * mid + .35 * wide, 0, 1)[..., None]; C[1] = k * (1 - .30 * dirt) + .30 * dirt * col('#6f6659')
# an alley: poured cement, joints, wet stains
a = flat('#8d8a83', (grain, .10), (fine, .07), (mid, .08), (wide, .09)); j = np.minimum(np.abs(y - 4), np.abs(x - 256 * 0 - 508)); a *= (1 - .45 * np.clip((3 - j) / 2, 0, 1))[..., None]; a *= (1 - .22 * spots(31, .7, 3, 14))[..., None]; C[2] = a
grass = lambda h, s: flat(h, (noise(70, 256, s, .1), .35), (noise(12, 60, s + 1, .5), .22), (noise(2, 9, s + 2), .16))
b = grass('#565f39', 41); e = flat('#7b6a50', (grain, .2), (mid, .15)); m = np.clip(noise(3, 14, 44) * .8 - .55, 0, 1)[..., None]; C[3] = grass('#4b5a36', 51); C[5] = b * (1 - m) + e * m
# a square: grey granite slabs of 50 cm
n = 6; w = S / n; bi, bj = (x // w).astype(int), (y // w).astype(int); u, v = (x % w), (y % w); gr = np.minimum(np.minimum(u, w - u), np.minimum(v, w - v)); C[6] = np.ones((S, S, 1)) * col('#a5a29b') * (1 + g.normal(0, .07, (n, n))[bj, bi] + .12 * grain + .06 * wide)[..., None] * (1 - .45 * np.clip((2 - gr) / 1.5, 0, 1))[..., None]
C[7] = flat('#77706a', (noise(25, 90, 61, .1), .42), (mid, .10)); b8 = flat('#8f887b', (grain, .09), (fine, .06), (mid, .05), (wide, .06)); j8 = np.minimum(np.abs(y % 256 - 3), np.abs(x % 256 - 3)); b8 *= (1 - .38 * np.clip((2.6 - j8) / 2, 0, 1))[..., None]; m8 = (.35 * np.clip(noise(3, 18, 72, .8) - .9, 0, 1))[..., None]; C[8] = b8 * (1 - m8) + m8 * col('#5c6248'); C[9] = flat('#9a978f', (grain, .14), (fine, .08), (mid, .08))
soil = np.clip(.5 + .5 * mid + .35 * wide, 0, 1)[..., None]; dirty = lambda k, d=.28: k * (1 - d * soil) + d * soil * col('#6f6659'); worn = (1 + .10 * grain + .07 * mid + .10 * wide)[..., None]
# six-sided blocks of 24 cm across their flats, as on Vạn Bảo: rows that fit the cell
nx, ny = 12, 14; hx, hy = S / nx, S / ny; best = np.full((S, S), 1e9); second = best.copy(); who = np.zeros((S, S), int)
for r in range(-1, ny + 1):
    for c in range(-1, nx + 1):
        cx, cy = (c + .5 * (r % 2) + .25) * hx, (r + .5) * hy; dx, dy = np.abs(x - cx) / hx, np.abs(y - cy) / hy; d = np.maximum(dx * 2, dx + dy * 1.5) ; m = d < best; second = np.where(m, best, np.minimum(second, d)); who = np.where(m, (r % ny) * nx + c % nx, who); best = np.where(m, d, best)
C[12] = dirty(np.ones((S, S, 1)) * col('#9d998f') * (1 + g.normal(0, .08, nx * ny)[who])[..., None] * worn * (1 - .55 * np.clip((.055 - (second - best)) / .05, 0, 1))[..., None])
# interlocking zigzag blocks, bands of dull red and straw
m_ = 8; zz = np.abs(((x / S * 24) % 2) - 1) * (S / 24) * .55; row = (y + zz) / (S / 24); bi = np.floor(row).astype(int) % 24; colm = np.floor(x / S * 12 + (bi % 2) * .5).astype(int) % 12; fr = row % 1; fx = (x / S * 12 + (bi % 2) * .5) % 1; j = np.minimum(np.minimum(fr, 1 - fr) * (S / 24), np.minimum(fx, 1 - fx) * (S / 12))
C[13] = dirty(np.where((bi % 6 < 4)[..., None], col('#9c6350'), col('#a8966d')) * (1 + g.normal(0, .10, (24, 12))[bi, colm])[..., None] * worn * (1 - .5 * np.clip((1.9 - j) / 1.4, 0, 1))[..., None], .32)
# grey squares of 37 cm, five ribs to a square, their way turned by turns; some of them broken
n = 8; w = S / n; bi, bj = (x // w).astype(int), (y // w).astype(int); u, v = (x % w) / w, (y % w) / w; rb = np.where((bi + bj) % 2 == 0, u, v); q = np.abs((rb * 5) % 1 - .5) * 2; gr = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); br = (g.random((n, n)) < .12)[bj, bi] * np.clip(1 - np.abs(noise(3, 10, 95, 1.2)) * 18, 0, 1)
C[14] = dirty(np.ones((S, S, 1)) * col('#9b968c') * (1 + g.normal(0, .08, (n, n))[bj, bi])[..., None] * worn * (1 - .20 * np.clip((q - .72) / .2, 0, 1) * (gr > .07))[..., None] * (1 - .5 * np.clip((.03 - gr) / .02, 0, 1))[..., None] * (1 - .55 * br)[..., None])
# dark red clay tiles of 30 cm with nine small squares pressed into each
n = 10; w = S / n; bi, bj = (x // w).astype(int), (y // w).astype(int); u, v = (x % w) / w, (y % w) / w; a3 = np.minimum(np.abs((u * 3) % 1 - .5), np.abs((v * 3) % 1 - .5)); gr = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v))
C[15] = dirty(np.ones((S, S, 1)) * col('#8f4f3c') * (1 + g.normal(0, .11, (n, n))[bj, bi])[..., None] * worn * (1 - .22 * np.clip((np.maximum(np.abs((u * 3) % 1 - .5), np.abs((v * 3) % 1 - .5)) - .40) / .06, 0, 1))[..., None] * (1 - .5 * np.clip((.035 - gr) / .02, 0, 1))[..., None], .34)
wear = np.clip(1.25 - .55 * np.abs(noise(24, 120, 81, .5)) - .25 * np.clip(mid, 0, 2), .25, 1)[..., None]; C[10] = col('#d9d7cf') * wear + col('#5f5e5c') * (1 - wear); C[11] = np.clip(.5 + .17 * noise(1, 9, 91, 1.1), 0, 1)[..., None] * np.ones(3)
for i, k in ((1, .36), (13, .46), (15, .42)): l = (C[i] @ np.array([.3, .59, .11]))[..., None]; C[i] = C[i] * (1 - k) + l * np.array([1.05, 1., .92]) * k      # (the dust of the street over the red ones)
sh = np.zeros((4 * S, 4 * S, 3), np.uint8)
for i in range(16): r, c = divmod(i, 4); q = C[i] if i == 11 else enc(np.clip(C[i], 0, 1)); sh[r * S:(r + 1) * S, c * S:(c + 1) * S] = (np.clip(q, 0, 1) * 255 + .5).astype(np.uint8)
Image.fromarray(sh).save('/home/claude/hn/kit/ground.webp', quality=80, method=6); Image.fromarray(cv2.resize(sh, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)).save('/tmp/ground.jpg', quality=88)
import os; print(os.path.getsize('/home/claude/hn/kit/ground.webp'))
