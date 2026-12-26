"""python3 skins.py : what the school's quarter wears, drawn here from nothing (no picture is in it) → ../../../world/detech/skins.webp (cells of 512, 5 a row: plan.js, SKIN names them), cuts.webp (what is cut out: leaves, bars, nets)
Each cell lies over and over without an edge, but the two of windows (4 x 4 and 2 x 2 pictures in one). How many metres a cell is: plan.js"""
import numpy as np, cv2, os
S = 512; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../world/detech/'); g = np.random.default_rng(2008); y, x = np.mgrid[0:S, 0:S].astype(np.float32)
def noise(lo, hi, seed, p=1.):
    """noise whose waves are lo … hi to the cell's width, without an edge; mean 0, about 1 wide"""
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); a, b = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(a, b); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return ((n - n.mean()) / n.std()).astype(np.float32)
def col(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
def mix(a, b, t): t = np.clip(t, 0, 1); t = t[..., None] if t.ndim == 2 else t; return a * (1 - t) + b * t
def flat(h, *layers): a = np.ones((S, S, 1), np.float32) * col(h); m = 1 + sum(n[..., None] * k for n, k in layers); return a * np.clip(m, .3, 1.9)
grain, fine, mid, wide = noise(60, 256, 1, .2), noise(20, 90, 2, .6), noise(5, 24, 3), noise(1, 5, 4)
spots = lambda seed, t, lo=14, hi=60: np.clip((noise(lo, hi, seed, .8) - t) * 3, 0, 1)
def scatter(a, n, seed, size, colours, squash=.7, shade=.55, wrap=True):
    """stones and shards let into a ground, each with its shadow on one side"""
    r = np.random.default_rng(seed); im = a.astype(np.float32).copy()
    for _ in range(n):
        cx, cy = r.uniform(0, S, 2); s = r.uniform(*size); k = int(r.integers(4, 8)); t = np.sort(r.uniform(0, 2 * np.pi, k)); q = np.stack([np.cos(t) * s * r.uniform(.7, 1.1, k), np.sin(t) * s * squash * r.uniform(.7, 1.1, k)], 1); w = r.uniform(0, np.pi); q = q @ np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]]); c = col(colours[int(r.integers(len(colours)))]) * r.uniform(.82, 1.12)
        for ox in ((-S, 0, S) if wrap else (0,)):
            for oy in ((-S, 0, S) if wrap else (0,)):
                if not (-s < cx + ox < S + s and -s < cy + oy < S + s): continue
                p = ((q + [cx + ox, cy + oy]) * 16).astype(np.int32); cv2.fillPoly(im, [p + int(16 * max(1, s * .22))], tuple(float(v) for v in im[int(cy) % S, int(cx) % S] * shade), cv2.LINE_AA, 4); cv2.fillPoly(im, [p], tuple(float(v) for v in c), cv2.LINE_AA, 4)
    return im
def blades(a, n, seed, length, colours, lean=.5):
    """grass seen from above and a little aside: short strokes, the dark ones first"""
    r = np.random.default_rng(seed); im = a.astype(np.float32).copy(); P = r.uniform(0, S, (n, 2)); K = np.sort(r.uniform(0, 1, n))
    for (cx, cy), k in zip(P, K):
        l = r.uniform(*length); t = -np.pi / 2 + r.normal(0, lean); c = col(colours[min(len(colours) - 1, int((k * .8 + r.uniform(0, .2)) * len(colours)))]) * r.uniform(.8, 1.15); dx, dy = np.cos(t) * l, np.sin(t) * l
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -l < cx + ox < S + l and -l < cy + oy < S + l: cv2.line(im, (int((cx + ox) * 16), int((cy + oy) * 16)), (int((cx + ox + dx) * 16), int((cy + oy + dy) * 16)), tuple(float(v) for v in c), 1, cv2.LINE_AA, 4)
    return im
C = {}
# ── grounds
tr = np.clip(1 - np.abs(((x / S * 2 + .12 * noise(1, 3, 7) ) % 1) - .5) * 6, 0, 1)                                      # (where wheels go)
C['earth'] = scatter(mix(flat('#b09c84', (grain, .07), (fine, .06), (mid, .06), (wide, .05)), flat('#8f7a62', (grain, .08), (mid, .08)), spots(12, .9, 2, 9) * .55 + tr * .18), 420, 13, (1., 3.4), ['#c9bba6', '#9a8b78', '#7f7263', '#b8674a'])
b = mix(flat('#8b7d5e', (grain, .14), (mid, .12)), flat('#5a6238', (fine, .14), (mid, .08)), .72 + .35 * noise(2, 12, 15)); C['grass'] = blades(b, 5200, 16, (6, 20), ['#454f2d', '#535e33', '#66703e', '#7a804a', '#9c9460'])
C['scrub'] = blades(mix(flat('#4b4a30', (grain, .18), (mid, .16)), flat('#414c2b', (fine, .18), (mid, .12)), .7 + .4 * noise(2, 10, 17)), 6800, 18, (8, 26), ['#2c361f', '#374326', '#46532d', '#586537', '#6f7845'], .9)
j = np.minimum(np.abs(x % 256 - 128), np.abs(y % 256 - 128)); cr = np.clip(1 - np.abs(noise(2, 10, 21, 1.4)) * 30, 0, 1) * (noise(1, 4, 22) > .35)
C['concrete'] = mix(flat('#aea79b', (grain, .05), (fine, .035), (mid, .025), (wide, .04)), col('#7d766b') * np.ones((S, S, 1), np.float32), np.clip((2.2 - j) / 2, 0, 1) * .55 + cr * .45 + spots(23, .8, 3, 16) * .28)
C['sand'] = scatter(flat('#bfa98a', (grain, .06), (fine, .04), (mid, .04), (wide, .04)), 160, 25, (1., 2.4), ['#d8c8ac', '#a8947a'])
# (zigzag blocks of cement, 12 cm across, as in the yard before the school)
m = 16; h = S / m; row = np.floor(y / h).astype(int); fy = (y % h) / h; zz = np.abs(((x / S * m * 1.0) % 1) - .5) * h * .42; yy = (y + zz) % S; row = np.floor(yy / h).astype(int) % m; fy = (yy % h) / h; bx = (x / S * m / 1.5 * 1.5 + (row % 2) * .5) / 1.0; cx_ = np.floor(bx / 2).astype(int) % (m // 2); fx = (bx / 2) % 1
t = g.normal(0, .07, (m, m // 2))[row, cx_]; ed = np.minimum(np.minimum(fy, 1 - fy) * h, np.minimum(fx, 1 - fx) * 2 * S / m); C['paver'] = mix(flat('#99948a', (grain, .07), (fine, .05), (wide, .07)) * (1 + t)[..., None], flat('#6d655a', (mid, .1)), np.clip((2.0 - ed) / 1.5, 0, 1) * .8 + spots(31, 1.0, 2, 10) * .4)
# (six-sided ones of 25 cm, as under the motorbikes)
nx, ny = 8, 9.2376; ny = 10; hx, hy = S / nx, S / ny; best = np.full((S, S), 1e9, np.float32); sec = best.copy(); who = np.zeros((S, S), int)
for r in range(-1, ny + 1):
    for c in range(-1, nx + 1):
        dx, dy = np.abs(x - (c + .5 * (r % 2) + .25) * hx) / hx, np.abs(y - (r + .5) * hy) / hy; d = np.maximum(dx * 2, dx + dy * 1.5); k = d < best; sec = np.where(k, best, np.minimum(sec, d)); who = np.where(k, (r % ny) * nx + c % nx, who); best = np.where(k, d, best)
C['hex'] = mix(flat('#8b8178', (grain, .07), (fine, .06), (wide, .09)) * (1 + g.normal(0, .08, nx * ny)[who])[..., None], col('#4d453d') * np.ones((S, S, 1), np.float32), np.clip((.05 - (sec - best)) / .035, 0, 1) * .85 + spots(33, 1.1, 3, 12) * .35)
C['rubble'] = scatter(scatter(flat('#9c8a76', (grain, .12), (mid, .14), (wide, .1)), 420, 35, (3, 10), ['#a89f92', '#8d857a', '#b5674a', '#a4553c', '#c2b8a8']), 160, 36, (8, 20), ['#b9b1a4', '#a65a40', '#9c948a', '#d0c7b8'], .6)
# (the roadways of the rest of the city, world/city/ground.webp 0: a worn even grey, warm rather than blue, with next to no marks on it; of one that has more the eye makes a pattern when it lies over and over)
C['asphalt'] = mix(flat('#8b8986', (grain, .05), (fine, .018), (mid, .008), (wide, .014)), col('#6f6d6b') * np.ones((S, S, 1), np.float32), np.clip(1 - np.abs(noise(2, 9, 37, 1.4)) * 30, 0, 1) * (noise(1, 4, 40) > .7) * .5)
C['road'] = scatter(mix(flat('#75726f', (grain, .09), (mid, .03), (wide, .04)), flat('#a3927f', (grain, .07), (mid, .04)), .34 + .17 * noise(1, 5, 38) + .06 * noise(5, 20, 39)), 260, 34, (.8, 1.9), ['#8d8a86', '#5f5d5b', '#b5a793'])
# ── walls
st = np.zeros((S, S), np.float32); r = np.random.default_rng(41)
for _ in range(46): u0 = r.integers(S); w_ = r.uniform(3, 16); l = r.uniform(60, 330); prof = np.exp(-(np.minimum(np.abs(x - u0), S - np.abs(x - u0)) / w_) ** 2); st += prof * np.clip(1 - y / l, 0, 1) * r.uniform(.1, .5)
C['stucco'] = flat('#f4f1ea', (grain, .018), (fine, .014), (mid, .012), (wide, .016)); C['stucco'] = mix(C['stucco'], col('#a59c8c') * np.ones((S, S, 1), np.float32), np.clip(st, 0, 1) * .30 * np.clip(1.15 - y / S, 0, 1))                       # (rain runs down from the ledges: strongest at the top of a storey)
C['plain'] = flat('#f2f1ee', (grain, .02), (mid, .015), (wide, .02))
rib = (x / S * 26) % 1; sh = .5 + .5 * np.cos(2 * np.pi * rib); C['sheet'] = flat('#eceae6', (fine, .03), (wide, .05)) * (.62 + .42 * sh)[..., None]; C['sheet'] = mix(C['sheet'], col('#8a6a4e') * np.ones((S, S, 1), np.float32), spots(43, 1.0, 3, 20) * .30 + np.clip(1 - np.abs(y % 256 - 6) / 5, 0, 1) * .25)
bd = np.minimum(np.abs(y % 64), np.abs(y % 64 - 64)); tie = np.clip(1 - np.hypot((x % 128) - 64, (y % 128) - 32) / 4, 0, 1); C['raw'] = mix(flat('#a19d96', (grain, .05), (fine, .04), (mid, .03), (wide, .05)), col('#6f6a63') * np.ones((S, S, 1), np.float32), np.clip((1.6 - bd) / 1.6, 0, 1) * .4 + tie * .7 + spots(45, .9, 2, 12) * .3)
n = 40; h = S / n; row = np.floor(y / h).astype(int); w_ = S / 14; bx = x / w_ + (row % 2) * .5; k = np.floor(bx).astype(int) % 14; ed = np.minimum(np.minimum(y % h, h - y % h), np.minimum(bx % 1, 1 - bx % 1) * w_); C['brick'] = mix(flat('#9f5641', (grain, .09), (fine, .08)) * (1 + g.normal(0, .13, (n, 14))[row % n, k])[..., None], flat('#a39a8c', (grain, .08)), np.clip((1.7 - ed) / 1.2, 0, 1))
n = 12; h = S / n; row = np.floor(y / h).astype(int); bx = x / S * 16 + (row % 2) * .5; k = np.floor(bx).astype(int) % 16; fx, fy = bx % 1, (y % h) / h; C['tile'] = flat('#94473a', (grain, .08), (mid, .08), (wide, .1)) * (1 + g.normal(0, .1, (n, 16))[row % n, k])[..., None] * (.62 + .45 * np.sin(np.pi * fx) ** .6 * np.clip(fy * 3 + .35, 0, 1))[..., None]
# ── what a building wears while it is built: floors behind a black net, behind a green one (6.4 m: two floors)
def net(tone, seed, seen):
    fl = np.clip(1 - np.abs((y % 256) - 20) / 16, 0, 1); po = np.clip(1 - np.abs((x % 128) - 64) / 3, 0, 1); dk = np.ones((S, S, 1), np.float32) * col('#23211f') * (.8 + .5 * np.clip(noise(2, 9, seed), -1, 1) * .3)[..., None]; a = mix(dk, flat('#a29c92', (mid, .1)), fl * .9); a = mix(a, col('#8d8478') * np.ones((S, S, 1), np.float32), po * .55)
    f = noise(1, 4, seed + 1); v = np.clip(.5 + .2 * f + .14 * np.sin(x / S * 2 * np.pi * 5 + 2.2 * noise(1, 3, seed + 2)), 0, 1); return mix(a, flat(tone, (grain, .16), (mid, .05)) * (.72 + .5 * v)[..., None], np.clip(1 - seen * (.7 + .5 * noise(2, 7, seed + 3)), .35, 1))
C['netblack'], C['netgreen'] = net('#3c3a3b', 51, .34), net('#4a7560', 55, .30)
C['granite'] = flat('#7c4b40', (grain, .2), (fine, .05), (wide, .05)); C['granite'] = mix(C['granite'], col('#c9b3a6') * np.ones((S, S, 1), np.float32), (noise(90, 256, 57, .1) > 1.5) * .5)
# ── windows, 16 of them: 128 across each (their panes; frames are drawn, or built where he comes near)
def pane(w, h, top, low, seed, blind=None, dark=.0):
    """the glass of a window: the sky in it above, darker below; a blind behind"""
    r = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); a = col(top) + (col(low) - col(top)) * (yy / h)[..., None]; a = a * (1 + .10 * np.sin(xx / w * 5 + yy / h * 3 + r.uniform(0, 6)))[..., None] * (1 - dark)
    if blind: q = np.abs(((xx / w * blind[1]) % 1) - .5) * 2; a = a * (1 - blind[2]) + blind[2] * col(blind[0]) * (.72 + .35 * q ** .5)[..., None]
    return a.astype(np.float32)
def bars(a, xs, ys, c, t, edge=None):
    h, w = a.shape[:2]; e = edge or t
    for v in xs: cv2.rectangle(a, (int(v * w - t / 2), 0), (int(v * w + t / 2), h), tuple(float(q) for q in col(c)), -1)
    for v in ys: cv2.rectangle(a, (0, int(v * h - t / 2)), (w, int(v * h + t / 2)), tuple(float(q) for q in col(c)), -1)
    cv2.rectangle(a, (0, 0), (w - 1, h - 1), tuple(float(q) for q in col(c)), int(e)); return a
G, D_, B_ = ('#7fb39a', '#2f5a4a'), ('#5d6870', '#22272b'), ('#7fb2d6', '#2b5f8c')
W = [bars(pane(128, 128, *G, 1), [.5], [.3], '#26352f', 5), bars(pane(128, 128, *G, 2, None, .25), [.5], [.24], '#26352f', 5), bars(pane(128, 128, *G, 3), [.5], [.2, .5, .8], '#2f3f38', 5), bars(pane(128, 128, *D_, 4), [.33, .67], [.3], '#3a3f42', 4),
     bars(pane(128, 128, *B_, 5), [.5], [.5], '#a9bccb', 4, 3), bars(pane(128, 128, '#8fc0dd', '#3f7aa6', 6), [.5], [.5], '#b7c7d2', 4, 3), bars(pane(128, 128, *D_, 7, ('#c9c4b4', 9, .45)), [.25, .5, .75], [.28], '#e8e6de', 5), bars(pane(128, 128, *D_, 8), [.5], [], '#dcd9d0', 6),
     bars(pane(128, 128, '#4b5358', '#1c2023', 9), [], [], '#1a1c1e', 3), bars(pane(128, 128, '#8d9aa2', '#3c464d', 10), [.5], [.35], '#6d7479', 5), bars(pane(128, 128, '#6f8f8a', '#2b4540', 11), [.33, .67], [.25, .62], '#d5d2c6', 5), bars(pane(128, 128, '#56606a', '#20262c', 12, ('#8fb0b8', 11, .5)), [.5], [.3], '#e9e7e0', 6),
     mix(np.ones((128, 128, 1), np.float32) * col('#d9d8d2'), np.ones((128, 128, 1), np.float32) * col('#5a5b58'), (((np.mgrid[0:128, 0:128][0] % 9) < 3) * .8).astype(np.float32)), bars(pane(128, 128, '#2f2b28', '#171513', 14), [], [], '#8e8a82', 5), bars(pane(128, 128, '#9fb7bd', '#5b7780', 15), [.2, .4, .6, .8], [.5], '#e4e3dc', 3), pane(128, 128, '#1b1b1c', '#0f0f10', 16)]
sh = np.zeros((S, S, 3), np.float32)
for i, q in enumerate(W): sh[i // 4 * 128:i // 4 * 128 + 128, i % 4 * 128:i % 4 * 128 + 128] = q
C['panes'] = sh
# (four large ones, of the school's own: behind blinds that hang upright, behind a drawn curtain, dark, the door's)
big = np.zeros((S, S, 3), np.float32); big[:256, :256] = pane(256, 256, '#6f7f84', '#39474b', 21, ('#a9c0bf', 21, .66)); big[:256, 256:] = pane(256, 256, '#8fa3a8', '#48585c', 22, ('#c5cfca', 13, .55)); big[256:, :256] = pane(256, 256, '#4f5a5e', '#1d2325', 23); big[256:, 256:] = pane(256, 256, '#2e3533', '#141816', 24)
C['glass'] = big
SKIN = ['earth', 'grass', 'scrub', 'concrete', 'sand', 'paver', 'hex', 'rubble', 'road', 'stucco', 'plain', 'sheet', 'raw', 'brick', 'tile', 'netblack', 'netgreen', 'granite', 'panes', 'glass', 'asphalt']
assert set(SKIN) == set(C); A = np.zeros(((len(SKIN) + 4) // 5 * S, 5 * S, 3), np.uint8)
for i, k in enumerate(SKIN): A[i // 5 * S:i // 5 * S + S, i % 5 * S:i % 5 * S + S] = np.clip(C[k], 0, 255).astype(np.uint8)

# ── what is cut out (its fourth number: there or not): 256 across, 4 a row
Q = 256; K = {}
def leaf(im, x0, y0, l, w, t, c, bend=0.):
    n = 8; s = np.linspace(0, 1, n); a = t + bend * s; px = x0 + np.cumsum(np.r_[0, np.cos(a[1:]) * l / (n - 1)]); py = y0 + np.cumsum(np.r_[0, np.sin(a[1:]) * l / (n - 1)]); k = w * np.sin(np.pi * np.clip(s * .93 + .05, 0, 1)) ** .8; nx, ny = -np.sin(a), np.cos(a); p = np.r_[np.c_[px + nx * k, py + ny * k], np.c_[px - nx * k, py - ny * k][::-1]]
    cv2.fillPoly(im, [(p * 16).astype(np.int32)], (*[float(v) for v in col(c)], 255.), cv2.LINE_AA, 4)
def clear(): return np.zeros((Q, Q, 4), np.float32)
def pick(r, a, k=.12): c = col(a[int(r.integers(len(a)))]) * r.uniform(1 - k, 1 + k); return '#%02x%02x%02x' % tuple(int(np.clip(v, 0, 255)) for v in c)
r = np.random.default_rng(61); a = clear()                                                                             # tall grass
for i in range(150): x0 = r.uniform(18, Q - 18); l = r.uniform(60, 235) * (1 - abs(x0 / Q - .5) * .9); leaf(a, x0, Q + 2, l, r.uniform(1.3, 2.8), -np.pi / 2 + r.normal(0, .16), pick(r, ['#4c5a2b', '#5d6c33', '#74813f', '#8c8a4e', '#a89c62']), r.normal(0, .7))
K['blades'] = a; a = clear()                                                                                            # weeds with small white flowers
for i in range(90): x0 = r.uniform(24, Q - 24); l = r.uniform(60, 190); leaf(a, x0, Q + 2, l, r.uniform(1.4, 2.6), -np.pi / 2 + r.normal(0, .22), pick(r, ['#48602c', '#5a7236', '#6d8140']), r.normal(0, .5))
for i in range(190): x0, y0 = r.uniform(24, Q - 24), Q - r.uniform(8, 175); leaf(a, x0, y0, r.uniform(9, 24), r.uniform(2, 5), r.uniform(-np.pi, 0), pick(r, ['#4a6630', '#5d7a3a', '#76914a']), r.normal(0, .5))
for i in range(40): x0, y0 = r.uniform(26, Q - 26), Q - r.uniform(110, 225); cv2.circle(a, (int(x0), int(y0)), 3, (*[float(v) for v in col('#f3f1ea')], 255.), -1, cv2.LINE_AA); cv2.circle(a, (int(x0), int(y0)), 1, (*[float(v) for v in col('#d9b13a')], 255.), -1)
K['daisies'] = a; a = clear()                                                                                           # a hedge's leaves, yellow at the tips
for i in range(900): x0, y0 = r.uniform(-4, Q + 4), r.uniform(8, Q); top = 1 - y0 / Q; leaf(a, x0, y0, r.uniform(9, 19), r.uniform(2.4, 4.4), r.uniform(-np.pi, 0), pick(r, ['#8e9a3a', '#b2ad45', '#c9bd52'] if r.uniform() < .2 + .6 * top else ['#33461f', '#465e29', '#5d7633']), r.normal(0, .4))
K['hedge'] = a; a = clear()                                                                                             # broad leaves of what stands in the pots
for i in range(34): t = -np.pi / 2 + r.normal(0, .8); l = r.uniform(40, 130); x1, y1 = Q / 2 + np.cos(t) * l * .55 + r.normal(0, 16), Q - 14 + np.sin(t) * l * 1.25; cv2.line(a, (Q // 2, Q), (int(x1), int(y1)), (*[float(v) for v in col('#4a4630')], 255.), 2, cv2.LINE_AA)
for i in range(120): t = -np.pi / 2 + r.normal(0, .9); d = r.uniform(30, 185); leaf(a, Q / 2 + np.cos(t) * d * .62, Q - 24 + np.sin(t) * d, r.uniform(26, 50), r.uniform(7, 13), t + r.normal(0, .8), pick(r, ['#23391f', '#2f4c28', '#3f6233', '#557a42']), r.normal(0, .6))
K['pot'] = a; a = clear()                                                                                               # iron bars, 1 m of them, dark red
for i in range(8): cv2.rectangle(a, (i * 32 + 14, 6), (i * 32 + 18, Q), (*[float(v) for v in col('#5d2f2a')], 255.), -1)
for v in (10, 60, 236): cv2.rectangle(a, (0, v - 4), (Q, v + 4), (*[float(q) for q in col('#6b3530')], 255.), -1)
K['bars'] = a; a = clear()                                                                                              # a hoist's lattice, orange; poles of a scaffold
cv2.rectangle(a, (4, 0), (18, Q), (*[float(v) for v in col('#c4602a')], 255.), -1); cv2.rectangle(a, (Q - 18, 0), (Q - 4, Q), (*[float(v) for v in col('#c4602a')], 255.), -1)
for i in range(3): cv2.line(a, (10, int(i * Q / 2)), (Q - 10, int((i + 1) * Q / 2)), (*[float(v) for v in col('#b5552a')], 255.), 9, cv2.LINE_AA); cv2.line(a, (10, int(i * Q / 2)), (Q - 10, int(i * Q / 2)), (*[float(v) for v in col('#b5552a')], 255.), 9, cv2.LINE_AA)
K['hoist'] = a; a = clear()
for v in (32, 160): cv2.rectangle(a, (v - 3, 0), (v + 3, Q), (*[float(q) for q in col('#8f6d4a')], 255.), -1); cv2.rectangle(a, (0, v - 3), (Q, v + 3), (*[float(q) for q in col('#8f6d4a')], 255.), -1)
cv2.line(a, (32, 160), (160, 32), (*[float(q) for q in col('#8a6644')], 255.), 5, cv2.LINE_AA); K['poles'] = a; a = clear()   # broad green mesh round a site
yy, xx = np.mgrid[0:Q, 0:Q]; hole = ((xx % 8) > 5) & ((yy % 8) > 5); a[..., :3] = col('#3f7a5c') * (1 + .08 * noise(1, 5, 71)[:Q, :Q, None]); a[..., 3] = np.where(hole, 0, 255); K['mesh'] = a
CUT = ['blades', 'daisies', 'hedge', 'pot', 'bars', 'hoist', 'poles', 'mesh']; E = np.zeros((2 * Q, 4 * Q, 4), np.uint8)
def bleed(a):
    """colour carried out past the edges, so that none of the empty ground shows where the picture is made small"""
    c, m = a[..., :3].copy(), (a[..., 3] > 127).astype(np.float32)
    if m.sum() < 9: return a
    acc, w_ = np.zeros_like(c), np.zeros_like(m)
    for s in (2, 6, 18, 50): acc += cv2.GaussianBlur(c * m[..., None], (0, 0), s) / s ** 2; w_ += cv2.GaussianBlur(m, (0, 0), s) / s ** 2
    f = acc / np.maximum(w_, 1e-9)[..., None]; out = a.copy(); out[..., :3] = np.where(m[..., None] > 0, c, f); return out
for i, k in enumerate(CUT): E[i // 4 * Q:i // 4 * Q + Q, i % 4 * Q:i % 4 * Q + Q] = np.clip(bleed(K[k]), 0, 255).astype(np.uint8)
os.makedirs(OUT, exist_ok=True); from PIL import Image
Image.fromarray(A).save(OUT + 'skins.webp', quality=82, method=6); Image.fromarray(E).save(OUT + 'cuts.webp', quality=84, method=6, exact=True)
print({k: os.path.getsize(OUT + k) for k in ('skins.webp', 'cuts.webp')})
if __name__ == '__main__': Image.fromarray(cv2.resize(A, None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA)).save('/tmp/skins.jpg', quality=88); z = E.astype(np.float32); Image.fromarray((z[..., :3] * z[..., 3:] / 255 + np.array([190, 200, 210]) * (1 - z[..., 3:] / 255)).astype(np.uint8)).save('/tmp/cuts.jpg', quality=88)
