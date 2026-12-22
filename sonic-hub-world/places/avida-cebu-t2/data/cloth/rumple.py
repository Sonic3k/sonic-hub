"""How cotton lies that was slept in or washed and hung up: small creases, finer than the cloth of scenes.py has points. Not one of them is his (the pictures are too coarse for that): their kind is, that of the
creases he did leave on the fitted sheet (wrinkle.py) — straight or a little bent, drawn to a point at both ends, a sharp crest with a shallow trough along one side, most of them in sheaves that run one way,
some across them, and where two meet a corner.

    python3 rumple.py   → ../../world/rumple.webp: a normal map, 0.6 m × 0.6 m, that goes on over its edges"""
import os
import numpy as np
from PIL import Image

N, SIDE = 640, .6; rng = np.random.default_rng(23); d = SIDE / N; g = (np.arange(N) + .5) * d; X, Y = np.meshgrid(g, g); h = np.zeros((N, N)); near = lambda q: (q + SIDE / 2) % SIDE - SIDE / 2


def crease(x, y, a, L, high, w, bend, side):
    """one of them about (x, y): its way, half its length, how high, how wide its flanks are, how far it bends, on which side its trough lies"""
    global h
    px, py = near(X - x), near(Y - y); u, v = px * np.cos(a) + py * np.sin(a), -px * np.sin(a) + py * np.cos(a); v = v - bend * (u / L) ** 2 * L; t = np.clip(1 - np.abs(u / L), 0, 1) ** .8; k = w * (.5 + .7 * t)
    h += high * t * (np.exp(-np.abs(v) / k) - .45 * np.exp(-((v * side - 2.3 * k) / (1.5 * k)) ** 2))


for sheaf in range(13):                                                # sheaves: five to nine side by side, a finger or two apart, running out in a fan
    x, y, a, n = *rng.uniform(0, SIDE, 2), rng.uniform(0, np.pi), rng.integers(5, 10); gap, fan = rng.uniform(.013, .024), rng.uniform(-.09, .09)
    for i in range(n):
        o = (i - (n - 1) / 2) * gap * rng.uniform(.8, 1.2); L = rng.uniform(.035, .095); crease(x - np.sin(a) * o + np.cos(a) * rng.normal(0, .02), y + np.cos(a) * o + np.sin(a) * rng.normal(0, .02), a + fan * (i - (n - 1) / 2) + rng.normal(0, .06), L, L * rng.uniform(.012, .028), rng.uniform(.0028, .005), rng.normal(0, .1), rng.choice([-1, 1]))
for i in range(46): L = rng.uniform(.014, .06); crease(*rng.uniform(0, SIDE, 2), rng.uniform(0, np.pi), L, L * rng.uniform(.012, .03), rng.uniform(.002, .0036), rng.normal(0, .12), rng.choice([-1, 1]))          # single ones, any way
f = np.fft.fftfreq(N, d); k = np.hypot(*np.meshgrid(f, f)); soft = np.exp(-(np.log(np.maximum(k, 1e-6) * .07) / .5) ** 2); soft[0, 0] = 0; q = np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(N, N))) * soft)); h += .0007 * q / q.std()          # (and between them it is not quite flat)
h = np.real(np.fft.ifft2(np.fft.fft2(h) * np.exp(-(k * .0013 * 2 * np.pi) ** 2 / 2))); gx, gy = [(np.roll(h, -1, a) - np.roll(h, 1, a)) / (2 * d) for a in (1, 0)]; n = np.stack([-gx * 1.6, gy * 1.6, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'world', 'rumple.webp'); Image.fromarray(np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)).save(out, quality=84, method=6)
print('slope %.2f in the middle, %.2f at most' % (np.median(np.hypot(gx, gy) * 1.6), np.percentile(np.hypot(gx, gy) * 1.6, 99)), os.path.getsize(out) // 1024, 'KB')
