"""How cotton lies that was slept in and pushed aside: the small folds of the top sheet in its heap, finer than the cloth of scenes.py has points. Not one of them is
his (the pictures are too coarse for that): their kind is — long crests drawn to a point, two to five centimetres apart, small ones between them (IMG_4537, IMG_4539).

    python3 rumple.py   → ../../world/rumple.webp: a normal map, 0.6 m × 0.6 m, that goes on over its edges"""
import os
import numpy as np
from PIL import Image

N, SIDE = 640, .6; rng = np.random.default_rng(11); f = np.fft.fftfreq(N, SIDE / N); fx, fy = np.meshgrid(f, f); k = np.hypot(fx, fy)


def noise(lam, width=.35, way=None, spread=.3):
    """a smooth random field that repeats, its waves about `lam` metres long, one deep; `way`: they all run in one direction, more or less"""
    g = np.exp(-(np.log(np.maximum(k, 1e-6) * lam) / width) ** 2); g[0, 0] = 0
    if way is not None: t = np.arctan2(fy, fx) - way; g = g * np.exp(-(np.sin(t) / spread) ** 2)
    n = np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(N, N))) * g)); return n / n.std()


def at(a, x, y):
    """a at (x, y) texels, round over its edges"""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; q = lambda di, dj: a[(j + dj) % N, (i + di) % N]; return (q(0, 0) * (1 - u) + q(1, 0) * u) * (1 - v) + (q(0, 1) * (1 - u) + q(1, 1) * u) * v


X, Y = np.meshgrid(np.arange(N, dtype=float), np.arange(N, dtype=float)); h = 0
for lam, amp, warp, ways in ((.12, .0125, .016, 4), (.062, .0066, .01, 5), (.034, .0026, .006, 6), (.02, .0008, .003, 6)):
    w = np.stack([noise(.26) for _ in range(ways)]); w = np.exp(2.6 * w); w /= w.sum(0); turn = rng.uniform(0, np.pi)          # (each part of the cloth is drawn one way, and the ways go over into one another)
    for q in range(ways):
        s = warp / SIDE * N; n = at(noise(lam, .3, turn + np.pi * q / ways + rng.uniform(-.2, .2)), X + s * noise(.14), Y + s * noise(.14))
        h = h + amp * w[q] * (1 - np.minimum(1, np.abs(n) / 1.05)) ** 1.5                   # (a crest where the field goes through nothing, sharp)
h = np.real(np.fft.ifft2(np.fft.fft2(h) * np.exp(-(k * .0016 * 2 * np.pi) ** 2 / 2)))
d = SIDE / N; gx, gy = [(np.roll(h, -1, a) - np.roll(h, 1, a)) / (2 * d) for a in (1, 0)]; n = np.stack([-gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'world', 'rumple.webp'); Image.fromarray(np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)).save(out, quality=84, method=6)
print('slope %.2f in the middle, %.2f at most' % (np.median(np.hypot(gx, gy)), np.percentile(np.hypot(gx, gy), 99)), os.path.getsize(out) // 1024, 'KB')
