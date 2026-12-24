"""python3 groundstreet.py <the sheet groundmore.py wrote> <out> : what the streets round Vạn Bảo are laid with, as pictures of 4/2017 show them from close by, in the same sheet of cells of 512 (4 a row, each 3 m square and without an edge):
0 the roadway anew: smooth, pale, a little blue, fine stones showing, no blotches · 2 the cement of lanes and yards: grey, smoothed by hand, a joint every three metres, hair cracks · 16 six-sided blocks of a dull rose, dusty, the joints dark · 17 kerbstones, a metre each, laid along the kerb · 18 the dust and the crumbs at the roadway's edge ·
19 fresher asphalt where it was mended"""
import sys, numpy as np, cv2
S = 512; g = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED)[..., :3]; assert g.shape[:2] == (2560, 2048), g.shape
enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055); col = lambda h: np.where((c := np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])) <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def noise(lo, hi, seed, p=1.):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); y, x = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(x, y); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
def put(i, a): r, c = divmod(i, 4); g[r * S:(r + 1) * S, c * S:(c + 1) * S] = (enc(np.clip(a, 0, 1))[..., ::-1] * 255 + .5).astype(np.uint8)
clip = lambda a, lo=0., hi=1.: np.clip(a, lo, hi); y, x = np.mgrid[0:S, 0:S]; one = np.ones((S, S, 1)); grain, fine, mid = noise(70, 256, 1, .1), noise(24, 90, 2, .5), noise(5, 20, 3)
def asphalt(h, seed, k=1.):
    st = noise(90, 230, seed, 0.); pale, dark = clip((st - 1.15) * 1.6), clip((-st - 1.25) * 1.6); m = 1 + k * (.045 * grain + .022 * fine + .012 * mid + .20 * pale - .20 * dark); return one * col(h) * m[..., None]
a = asphalt('#777673', 11); hair = clip(1 - np.abs(noise(2, 11, 21, 1.5)) * 60) * (noise(1, 3, 22) > .9); put(0, a * (1 - .30 * hair)[..., None]); put(19, asphalt('#605f5d', 12, 1.15))
m2 = 1 + .05 * grain + .05 * fine + .055 * mid + .045 * noise(1, 5, 51, 1.1); ed = np.minimum(np.minimum(x, S - x), np.minimum(y, S - y)); crack = clip(1 - np.abs(noise(2, 13, 52, 1.4)) * 70) * (noise(1, 3, 53) > .7); damp2 = clip((noise(2, 10, 54, 1.2) - 1.2) * 1.2)
put(2, one * col('#8c8983') * (m2 * (1 - .30 * clip((2.2 - ed) / 1.6)) * (1 - .22 * crack) * (1 - .16 * damp2))[..., None])
# six-sided blocks, 25 cm across their flats: rows that fit the cell
nx, ny = 12, 14; hx, hy = S / nx, S / ny; best = np.full((S, S), 1e9); second = best.copy(); who = np.zeros((S, S), int)
for r in range(-1, ny + 1):
    for c in range(-1, nx + 1): cx, cy = (c + .5 * (r % 2) + .25) * hx, (r + .5) * hy; dx, dy = np.abs(x - cx) / hx, np.abs(y - cy) / hy; d = np.maximum(dx * 2, dx + dy * 1.5); m = d < best; second = np.where(m, best, np.minimum(second, d)); who = np.where(m, (r % ny) * nx + c % nx, who); best = np.where(m, d, best)
q = np.random.default_rng(5); tone = q.normal(0, .075, nx * ny)[who]; grey = .55 * (q.random(nx * ny) < .05)[who][..., None]; gap = second - best; joint = clip((.085 - gap) / .055); lip = clip((.20 - gap) / .12) * (1 - joint); b = (col('#91776d') * (1 - grey) + col('#8f8780') * grey) * (1 + tone + .05 * grain + .03 * fine)[..., None]; dust = clip(.42 + .30 * mid + .25 * noise(1, 5, 4))[..., None]
b = b * (1 - .10 * lip[..., None]); b = b * (1 - .42 * dust) + .42 * dust * col('#94897f'); b = b * (1 - .62 * joint[..., None] * (1 - .35 * dust)); put(16, b)
# kerbstones: the picture runs along the kerb, a joint every metre, chipped at the joints, a dark run here and there
j = np.minimum(x % (S / 3), S / 3 - x % (S / 3)); wob = 1.4 + .9 * clip(noise(8, 60, 31, .5)); joint = clip((wob * 1.6 - j) / 1.2); chip = clip(1 - np.hypot(j / 9, 1) + .5) * (noise(10, 50, 32, .6) > .9); t = q.normal(0, .05, 3)[(x // (S / 3)).astype(int).clip(0, 2)]
k = one * col('#a19f98') * (1 + t + .06 * grain + .05 * fine + .05 * mid)[..., None]; run = clip((noise(3, 40, 33, .7) - .8) * .8)[..., None]; k = k * (1 - .28 * run); put(17, k * (1 - .60 * joint[..., None]) * (1 - .25 * chip[..., None]))
# the roadway's edge: dust, a little earth, crumbs of stone, a damp spot
d = one * col('#978c81') * (1 + .07 * grain + .05 * fine + .09 * mid)[..., None]; crumb = clip((noise(60, 200, 41, .2) - 1.7) * 1.4)[..., None]; damp = clip((noise(2, 9, 42, 1.2) - 1.0) * 1.4)[..., None]; d = d * (1 - .36 * damp); d = d * (1 - crumb) + crumb * col('#c9c2b6'); leaf = clip((noise(40, 90, 43, .4) - 2.35) * 3)[..., None]; put(18, d * (1 - leaf) + leaf * col('#6f5a38'))
# every cell goes into the file with eight pixels of its own other side round it: what the file's packing smears over a cell's edge is then its own (engine/city/city.js: cells, pad)
P = 8; out = np.zeros((g.shape[0] // S * (S + 2 * P), 4 * (S + 2 * P), 3), np.uint8)
for i in range(g.shape[0] // S * 4): r, c = divmod(i, 4); out[r * (S + 2 * P):(r + 1) * (S + 2 * P), c * (S + 2 * P):(c + 1) * (S + 2 * P)] = np.pad(g[r * S:(r + 1) * S, c * S:(c + 1) * S], ((P, P), (P, P), (0, 0)), 'wrap')
cv2.imwrite(sys.argv[2], out, [cv2.IMWRITE_WEBP_QUALITY, 74]); cv2.imwrite('/tmp/ground2.jpg', np.hstack([g[:512, :512], g[2048:, :]]), [1, 90])
