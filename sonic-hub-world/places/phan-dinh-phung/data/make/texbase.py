"""Pictures the surfaces wear, drawn here: each repeats without a seam (periodic noise), sizes in metres beside it."""
import numpy as np, cv2, os
OUT = '/home/claude/sch/tex'; os.makedirs(OUT, exist_ok=True)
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
