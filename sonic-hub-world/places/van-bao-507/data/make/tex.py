"""Pictures the surfaces wear, drawn here: each repeats without a seam (periodic noise), sizes in metres beside it."""
import numpy as np, cv2, os
OUT = '/home/claude/vb/make/tex'; os.makedirs(OUT, exist_ok=True)
def hexc(s): s = s.lstrip('#'); return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
def noise(h, w, cy, cx, seed, smooth=True):
    """periodic value noise 0…1: cy, cx cells down and across"""
    r = np.random.default_rng(seed).random((max(1, int(cy)), max(1, int(cx)))).astype(np.float32); p = 3; r = np.pad(r, p, mode='wrap'); sy, sx = h / max(1, int(cy)), w / max(1, int(cx))
    m = np.array([[1 / sx, 0, p - .5 + .5 / sx], [0, 1 / sy, p - .5 + .5 / sy]], np.float32); return np.clip(cv2.warpAffine(r, m, (w, h), flags=(cv2.INTER_CUBIC if smooth else cv2.INTER_LINEAR) | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT), 0, 1)
def fbm(h, w, cy, cx, seed, o=4, k=.5):
    s = 0; a = 1; t = 0
    for i in range(o): s = s + a * noise(h, w, cy * 2 ** i, cx * 2 ** i, seed + i * 17); t += a; a *= k
    return s / t
def warp(im, dx, dy):
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(im, (x + dx) % w, (y + dy) % h, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def mix(a, b, k): return a + (b - a) * k[..., None]
def normal(hm, k=1.):
    """a normal map from heights (in pixels), y up"""
    dx = (np.roll(hm, -1, 1) - np.roll(hm, 1, 1)) * .5 * k; dy = (np.roll(hm, -1, 0) - np.roll(hm, 1, 0)) * .5 * k; n = np.stack([-dx, dy, np.ones_like(dx)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True); return n * 127.5 + 127.5
def save(name, im, q=90, fmt='webp'):
    im = np.clip(im, 0, 255).astype(np.uint8); f = f'{OUT}/{name}.{fmt}'; im = im[..., None].repeat(3, 2) if im.ndim == 2 else im; im = im[..., [2, 1, 0, 3]] if im.shape[2] == 4 else im[..., ::-1]; cv2.imwrite(f, im, [cv2.IMWRITE_WEBP_QUALITY, q] if fmt == 'webp' else []); return f
def wood(h, w, base, dark, lite, seed, m=(1., .5), rings=9, wild=.5, pores=1., fig=.35):
    """wood, its grain along x: m = its size in metres (along, across)"""
    pxm = w / m[0]; bend = (fbm(h, w, max(1, m[1] * 3), max(1, m[0] * 1.2), seed, 3) - .5) * h * wild * .5; y = np.arange(h, dtype=np.float32)[:, None] + bend; nr = max(2, int(rings * m[1] / .5))
    a = np.sin(2 * np.pi * (y / h * nr) + 2.5 * np.sin(2 * np.pi * y / h * max(1, nr // 3))) * .5 + .5; a = a ** 1.6
    fine = noise(h, w, h / 2.2, max(1, m[0] * 4), seed + 5); mid = noise(h, w, h / 9, max(1, m[0] * 2.5), seed + 6); fine = warp(fine, 0, bend * .8); mid = warp(mid, 0, bend * .9); big = fbm(h, w, max(1, m[1] * 6), max(1, m[0] * 1.5), seed + 7, 3)
    k = np.clip(.34 * a * fig / .35 + .30 * mid + .22 * fine + .30 * big - .12, 0, 1); c = mix(hexc(dark), hexc(base), np.clip(k * 2, 0, 1)); c = mix(c, hexc(lite), np.clip(k * 2 - 1, 0, 1))
    p = noise(h, w, h / 1.6, max(2, m[0] * 26), seed + 9, False); p = np.clip((p - .80) * 5, 0, 1) * pores; c = c * (1 - .30 * p[..., None]); return c
def tiles(h, w, nx, ny, gap, seed, shift=0):
    """a grid of tiles over the picture: which tile each pixel is of (0…), how far in from its edge (px), its number's random 0…1 values"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); ty, tx = h / ny, w / nx; j = np.floor(y / ty).astype(int); xs = (x + (j % 2) * shift * tx) % w; i = np.floor(xs / tx).astype(int); u, v = xs - i * tx, y - j * ty; e = np.minimum(np.minimum(u, tx - u), np.minimum(v, ty - v)) - gap / 2; r = np.random.default_rng(seed).random((ny, nx, 4)); return j * nx + i, e, r[j % ny, i % nx], u / tx, v / ty
# ── what the flat wears ──
def laminate(name='laminate', seed=3, W=2048, H=1024, m=(2.4, 1.188), strip=.066):
    """the reddish floor boards: short strips, each its own tone (photographs of 22/9/2012, video of 9/6/2013)"""
    g = wood(H, W, '#8f5132', '#74402a', '#a86541', seed, m, 14, .25, .6, .3); rs = np.random.default_rng(seed); n = int(round(m[1] / strip)); sh = H / n; out = np.zeros((H, W, 3), np.float32); hm = np.zeros((H, W), np.float32)
    for j in range(n):
        y0, y1 = int(round(j * sh)), int(round((j + 1) * sh)); xs = [0]; 
        while xs[-1] < W: xs.append(xs[-1] + int(rs.uniform(.24, .5) * W / m[0]))
        xs[-1] = W; off0 = int(rs.integers(W)); 
        if W - xs[-2] < .12 * W / m[0]: xs.pop(-2)
        for a, b in zip(xs, xs[1:]):
            oy, ox = int(rs.integers(H - (y1 - y0))), int(rs.integers(W)); q = np.roll(g[oy:oy + y1 - y0], -ox, 1)[:, :b - a]; t = rs.normal(1, .07); warm = rs.normal(0, .025); q = q * t * np.array([1 + warm, 1, 1 - warm]); X = (np.arange(a, b) + off0) % W; out[y0:y1, X] = q; out[y0:y1, X[0]] *= .72; hm[y0:y1, X[0]] = -1.2
        out[y0] *= .80 if j % 3 else .55; hm[y0] = -1 if j % 3 else -2.4
    save(name, out); save(name + '_n', normal(cv2.GaussianBlur(hm, (0, 0), .8), .5), 88); return m
def woods():
    save('mahogany', wood(512, 1024, '#43150f', '#33100b', '#571d13', 11, (1.2, .6), 8, .5, .7)); save('redwood', wood(512, 1024, '#7a2f1c', '#632414', '#8f3f27', 12, (1.2, .6), 9, .4, .7)); save('honey', wood(512, 1024, '#975128', '#80421e', '#ae6535', 13, (1.2, .6), 9, .4, .6)); save('sofa', wood(512, 1024, '#7f3519', '#672812', '#974726', 14, (1.2, .6), 7, .5, .6)); save('pine', wood(512, 1024, '#c79a62', '#a47a45', '#dcb682', 15, (1.2, .6), 8, .5, .5))
def paint():
    h = fbm(512, 512, 40, 40, 21, 4, .6) * .7 + fbm(512, 512, 7, 7, 25, 3) * .6; save('paint_n', normal(h * 3.2, .5), 88); s = 1 - (fbm(512, 512, 3, 3, 31, 5) - .5) * .05; save('paint', np.stack([s * 255] * 3, 2) * .985)
    old = fbm(1024, 1024, 5, 5, 41, 6, .6); d = np.clip((old - .5) * 2.2, -.6, .6); st = noise(1024, 1024, 3, 90, 43); st = np.clip((st - .62) * 2.6, 0, 1) * fbm(1024, 1024, 4, 6, 47, 3); a = 1 - d * .10 - st * .22; save('oldpaint', np.stack([a * 250, a * 250 - st * 8, a * 250 - st * 20], 2)); save('oldpaint_n', normal(cv2.GaussianBlur(old, (0, 0), 1) * 26, .5), 86)
    c = fbm(1024, 1024, 6, 6, 51, 6, .62); f = noise(1024, 1024, 300, 300, 57); a = .80 + (c - .5) * .5 + (f - .5) * .12; save('concrete', np.stack([a * 240, a * 238, a * 232], 2)); save('concrete_n', normal(c * 24 + f * 1.6, .6), 86)
def yard():
    """the same cement out of doors, for places/ha-noi/world/concrete.webp (pavements, kerbs, yards, posts): on level ground the clouds of the one above looked like the shade of trees. A third of them, and in their place what is seen from close by: grain and small pits (saved beside it, as concrete_ngoai)"""
    c = fbm(1024, 1024, 6, 6, 51, 6, .62); f = noise(1024, 1024, 300, 300, 57); m = fbm(1024, 1024, 34, 34, 151, 3, .6); g = noise(1024, 1024, 480, 480, 157); r = np.random.default_rng(9); pit = np.zeros((1024, 1024), np.float32)
    for _ in range(900): x, y = r.integers(0, 1024, 2); cv2.circle(pit, (int(x), int(y)), int(r.integers(1, 3)), float(r.uniform(.2, 1)), -1, cv2.LINE_AA)
    a = .80 + (c - .5) * .17 + (m - .5) * .12 + (f - .5) * .12 + (g - .5) * .07 - cv2.GaussianBlur(pit, (0, 0), .8) * .10; a += (.80 + (c - .5) * .5 + (f - .5) * .12).mean() - a.mean(); save('concrete_ngoai', np.stack([a * 240, a * 238, a * 232], 2))      # (as light as it was: the light was traced with that)
def terracotta(n=2, seed=5, S=1024):
    """the kitchen's floor: fired-clay squares, 0.5 m, dark joints"""
    k, e, r, u, v = tiles(S, S, n, n, 7, seed); f = fbm(S, S, 9, 9, seed, 5, .6); g = noise(S, S, 260, 260, seed + 3); c = mix(hexc('#9a4a2c'), hexc('#bf6a42'), np.clip(f * .9 + (r[..., 0] - .5) * .35 + (g - .5) * .2, 0, 1)); j = np.clip(e / 1.6, 0, 1); c = mix(hexc('#5d4a40'), c, j); save('terracotta', c); save('terracotta_n', normal(np.clip(e, 0, 5) * .9 + f * 3, .5), 88)
def walltile(name, nx, ny, base, lite, gapc, seed, S=512, gap=4, rough=.6):
    k, e, r, u, v = tiles(S, S, nx, ny, gap, seed); f = fbm(S, S, 6, 6, seed, 4); c = mix(hexc(base), hexc(lite), np.clip(f * rough + r[..., 0] * .35, 0, 1)); c = mix(hexc(gapc), c, np.clip(e / 1.2, 0, 1)); save(name, c); save(name + '_n', normal(np.clip(e, 0, 4) * .9, .5), 88)
def cement(name='cement', S=1024, a='#a5402f', b='#d9b9a0', c='#8a2f24'):
    """the gallery's cement tiles, 20 cm, two by two: a red star in a pale ring (videos of 9/6/2013)"""
    n = 4; y, x = np.mgrid[0:S, 0:S].astype(np.float32); t = S / n; u, v = (x % t) / t - .5, (y % t) / t - .5; r = np.hypot(u, v); th = np.arctan2(v, u); star = .30 + .085 * np.cos(4 * th); ring = np.abs(r - .425); im = np.zeros((S, S, 3), np.float32); im[:] = hexc(b); s = lambda q, w=.008: np.clip(.5 - q / w, 0, 1)
    im = mix(im, hexc(a), s(r - star)); im = mix(im, hexc(b), s(np.abs(r - star * .62) - .012)); cr = np.hypot(np.abs(u) - .5, np.abs(v) - .5); im = mix(im, hexc(a), s(cr - .20)); im = mix(im, hexc(b), s(cr - .12)); im = mix(im, hexc(c), s(cr - .07)); im = mix(im, hexc(c), s(ring - .014)); f = fbm(S, S, 8, 8, 61, 5, .6); w = fbm(S, S, 3, 3, 67, 4); im = im * (.80 + f * .36)[..., None]; im = mix(im, hexc('#8f8074'), np.clip((w - .52) * 1.6, 0, .45)); k, e, rr, _, _ = tiles(S, S, n, n, 3, 71); im = im * (.93 + .14 * rr[..., :1]); im = mix(hexc('#5b4a40'), im, np.clip(e / 1.2 + .25, 0, 1)); save(name, im); save(name + '_n', normal(np.clip(e, 0, 3) * .8 + f * 2, .4), 86)
def stone(S=1024):
    """the wall of thin grey stones behind the fish tank"""
    rs = np.random.default_rng(81); im = np.zeros((S, S, 3), np.float32); hm = np.zeros((S, S), np.float32); y = 0; f = fbm(S, S, 14, 30, 83, 5, .6)
    while y < S:
        h = int(rs.uniform(26, 54)); h = S - y if S - y - h < 24 else h; x = 0; off = int(rs.integers(S))
        while x < S:
            w = int(rs.uniform(90, 330)); w = S - x if S - x - w < 60 else w; X = (np.arange(x, x + w) + off) % S; t = rs.uniform(.55, 1.12); tint = np.array([1, .985 + rs.normal(0, .02), .96 + rs.normal(0, .035)]); Y = slice(y, y + h); im[Y][:, X] = 0; z = rs.uniform(0, 14)
            for yy in range(y, y + h): im[yy, X] = 150 * t * tint * (.72 + .56 * f[yy, X])[:, None]; hm[yy, X] = z + 9 * f[yy, X]
            im[y:y + 3, X] *= .35; hm[y:y + 3, X] = -9; im[y:y + h, X[:3]] *= .4; hm[y:y + h, X[:3]] = -9; x += w
        y += h
    save('stone', im); save('stone_n', normal(cv2.GaussianBlur(hm, (0, 0), 1.2), .55), 86)
def cloths():
    S = 512; y, x = np.mgrid[0:S, 0:S].astype(np.float32); weave = (np.sin(x * np.pi / 2) * .5 + .5) * (np.sin(y * np.pi / 2) * .5 + .5); f = fbm(S, S, 30, 30, 91, 3); save('weave_n', normal(weave * 1.4 + f, .5), 86); save('cloth', np.stack([(.90 + .10 * weave + (f - .5) * .1) * 250] * 3, 2))
def granite():
    S = 512; a = noise(S, S, 170, 170, 101); b = noise(S, S, 60, 60, 103); c = np.full((S, S, 3), 26, np.float32); c += (np.clip((a - .72) * 4, 0, 1) * 95)[..., None]; c += (np.clip((b - .7) * 3, 0, 1) * np.array([60, 52, 46])[:, None, None]).transpose(1, 2, 0); save('granite', c)
def bamboo():
    """a blind of thin split bamboo gone grey outdoors: about two fifths of it are gaps, and light and roofs show through them (video 1:31, 2:04)"""
    S = 512; n = 64; im = np.zeros((S, S, 4), np.float32); f = noise(S, S, 64, 5, 111); g = noise(S, S, 256, 40, 113); p = S / n; im[..., :3] = hexc('#9a8a78')
    for i in range(n): a = int(i * p); im[a:a + 5, :, :3] = hexc('#b3a08c') * (.74 + .5 * f[a:a + 5, :, None]) * (.9 + .2 * g[a:a + 5, :, None]); im[a:a + 5, :, 3] = 255
    for q in (60, 188, 316, 444): im[:, q:q + 4, :3] = hexc('#7d6c58'); im[:, q:q + 4, 3] = 255
    save('bamboo', im)
if __name__ == '__main__':
    laminate(); woods(); paint(); yard(); terracotta(); walltile('kitchentile', 2, 4, '#e8dfc4', '#f2ead4', '#cfc4a8', 7); walltile('bathtile', 2, 2, '#dfe6e6', '#f0f4f3', '#b9c0be', 8); walltile('whitetile', 2, 4, '#eceae2', '#f6f5ef', '#c9c6bb', 9); cement(); stone(); cloths(); granite(); bamboo(); print(sorted(os.listdir(OUT)))
