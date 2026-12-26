"""python3 groundhex.py [out folder] : one more pavement, a file of its own (world/city/ground-42.webp) for a free cell of the city's sheet of grounds (rules.js: grounds; city.js puts it there): 512 dots for 3 m square, without an edge, 8 dots of its other side round it.
42 Phan Đình Phùng's walks as pictures of 1/2017 show them: six-sided blocks 25 cm across their flats, dull red, in it lozenges three metres long of ochre ones; the corners broken here and there, the joints full of earth, leaves trodden into both"""
import sys, os, numpy as np, cv2; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = (sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../../world/city') + '/ground-42.webp'; S, B = 512, 8
def noise(lo, hi, seed, p=1.):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(S, S))); y, x = np.meshgrid(np.fft.fftfreq(S) * S, np.fft.rfftfreq(S) * S, indexing='ij'); k = np.hypot(x, y); f *= ((k >= lo) & (k <= hi)) / np.maximum(k, 1) ** p; n = np.fft.irfft2(f, (S, S)); return (n - n.mean()) / n.std()
def hexes(nx, ny, seed):
    """each dot's block (its number, where its middle lies in the cell) and how near its joint is, in dots; rows run along x, every other one half a block along"""
    x, y = np.meshgrid(np.arange(S) + .5, np.arange(S) + .5); w, h = S / nx, S / ny; best = np.full((S, S), 1e9); second = best.copy(); who = np.zeros((S, S), int); C = []
    for j in range(-1, ny + 1):
        for i in range(-1, nx + 1):
            cx, cy = (i + .5 * (j % 2) + .25) * w, (j + .5) * h; d = np.hypot(x - cx, (y - cy) * (w * np.sqrt(3) / 2 / h)); n = (j % ny) * nx + i % nx; m = d < best; second = np.where(m, best, np.minimum(second, d)); best = np.where(m, d, best); who[m] = n
            if 0 <= j < ny and 0 <= i < nx: C.append((cx % S, cy % S))
    return who, np.array(C) / S, (second - best) / 2
lin = lambda h: (lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4))(np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])); enc = lambda x: np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 1e-9, 1) ** (1 / 2.4) - .055)
r = np.random.default_rng(42); who, C, edge = hexes(12, 14, 42); lozenge = np.abs(C[:, 0] - .5) + np.abs(C[:, 1] - .5) < .43; n = len(C); tone = np.exp(r.normal(0, .085, n)); warm = r.normal(0, .022, n); odd = r.random(n) < .04
base = np.where((lozenge ^ odd)[:, None], lin('#827762'), lin('#775f57')) * tone[:, None] * (1 + warm[:, None] * np.array([1., 0, -1.])); a = base[who]
a *= 1 + .06 * noise(40, 220, 1)[..., None] + .10 * noise(2, 9, 2)[..., None]; worn = np.clip(noise(3, 14, 3) * .5 + .15, 0, 1)[..., None]; a = a * (1 - .36 * worn) + lin('#857b70') * .36 * worn                  # worn pale, and the dust of the street in it
gap = np.clip(1 - (edge - .9 - .5 * noise(20, 90, 4)) / 1.3, 0, 1)[..., None]; a = a * (1 - .62 * gap) + lin('#4c443b') * .62 * gap; lip = np.clip(1 - np.abs(edge - 3.4) / 1.6, 0, 1)[..., None]; a *= 1 + .05 * lip                            # joints of earth, an edge that has kept its light
leaf = noise(60, 200, 5) > 2.75; a[leaf] = a[leaf] * .35 + lin('#8a7440') * .65; a[noise(50, 160, 6) > 2.9] *= .62
cell = (enc(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); Image.fromarray(np.pad(cell, ((B, B), (B, B), (0, 0)), mode='wrap')).save(OUT, quality=84, method=6); print(OUT, os.path.getsize(OUT), 'mean', cell.reshape(-1, 3).mean(0).round())
