"""python3 groundhex.py [out folder] : three more pavements, each a file of its own (world/city/ground-42.webp, ground-43.webp, ground-44.webp) for a free cell of the city's sheet of grounds (rules.js: grounds; city.js puts them there): 512 dots for 3 m square, without an edge, 8 dots of its other side round it.
42 Phan Đình Phùng's walks as pictures of 1/2017 show them: six-sided blocks 25 cm across their flats, dull red, in it lozenges three metres long of ochre ones; the corners broken here and there, the joints full of earth, leaves trodden into both
43 Cửa Bắc's as two pictures of 10/2014 show them: the same shape but small, 15 cm across, ochre gone dull, one in nine of a grey that was put in where some were missing
44 the blocks with a wavy edge of Kim Mã's belt and its north walk before 2015, the colour of sand (his pictures of 23/11 and 1/12/2010; 11/10/2014): the sheet's own such blocks (its cell 29, grey-brown) in that hue
45 the eight-sided blocks of Kim Mã's upper walk up to 2014, a dusty grey-brown, not rose (his pictures of 23/11/2010 and 1/5/2011): the sheet's cell 35 in that hue"""
import sys, os, numpy as np, cv2; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../../world/city'; S, B = 512, 8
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
def walk(no, nx, ny, second, hues, dust, joint, wide):
    """second: which blocks are of the second hue (from their middles and one throw of the dice each); wide: how far a joint reaches, in dots"""
    r = np.random.default_rng(no); who, C, edge = hexes(nx, ny, no); n = len(C); tone = np.exp(r.normal(0, .085, n)); warm = r.normal(0, .022, n); other = second(C, r.random(n))
    base = np.where(other[:, None], lin(hues[1]), lin(hues[0])) * tone[:, None] * (1 + warm[:, None] * np.array([1., 0, -1.])); a = base[who]; q = no * 6 - 251                                                                              # (its own noises: 1 to 6 for 42)
    a *= 1 + .06 * noise(40, 220, q)[..., None] + .10 * noise(2, 9, q + 1)[..., None]; worn = np.clip(noise(3, 14, q + 2) * .5 + .15, 0, 1)[..., None]; a = a * (1 - .36 * worn) + lin(dust) * .36 * worn                                      # worn pale, and the dust of the street in it
    gap = np.clip(1 - (edge - .9 * wide - .5 * noise(20, 90, q + 3)) / (1.3 * wide), 0, 1)[..., None]; a = a * (1 - .62 * gap) + lin(joint) * .62 * gap; lip = np.clip(1 - np.abs(edge - 3.4 * wide) / (1.6 * wide), 0, 1)[..., None]; a *= 1 + .05 * lip      # joints of earth, an edge that has kept its light
    leaf = noise(60, 200, q + 4) > 2.75; a[leaf] = a[leaf] * .35 + lin('#8a7440') * .65; a[noise(50, 160, q + 5) > 2.9] *= .62
    cell = (enc(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); f = f'{OUT}/ground-{no}.webp'; Image.fromarray(np.pad(cell, ((B, B), (B, B), (0, 0)), mode='wrap')).save(f, quality=84, method=6); print(f, os.path.getsize(f), 'mean', cell.reshape(-1, 3).mean(0).round())
walk(42, 12, 14, lambda C, u: (np.abs(C[:, 0] - .5) + np.abs(C[:, 1] - .5) < .43) ^ (u < .04), ('#775f57', '#827762'), '#857b70', '#4c443b', 1.)
walk(43, 19, 22, lambda C, u: u < .11, ('#8b7b4f', '#7d7f6a'), '#887d62', '#4a4433', .72)
def sand(no, cell, want):
    """a cell of the sheet of grounds in another hue: its light and dark as they are, its middle brought to `want`"""
    g = np.array(Image.open(OUT + '/ground.webp').convert('RGB')); P = S + 2 * B; r, c = cell // 4, cell % 4; a = g[r * P:r * P + P, c * P:c * P + P].astype(float) / 255; l = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); m = l.reshape(-1, 3).mean(0); d = (l / m).mean(2, keepdims=True); l = lin(want) * (.75 * d + .25 * l / m)
    f = f'{OUT}/ground-{no}.webp'; o = (enc(np.clip(l, 0, 1)) * 255 + .5).astype(np.uint8); Image.fromarray(o).save(f, quality=84, method=6); print(f, os.path.getsize(f), 'mean', o.reshape(-1, 3).mean(0).round())
sand(44, 29, '#b39b82')
sand(45, 35, '#8b7867')
