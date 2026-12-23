#!/usr/bin/env python3
"""The park's light, followed and packed: what park.c finds off the built park (export.mjs) → world/light.bin, read by park/light.js.

  node places/cebu/data/light/export.mjs && python3 places/cebu/data/light/bake.py [name …]      (names: only these grids anew, the others as they were)

Each stretch of ground that is built by hand has a grid of its own (BOXES). The file: a little-endian count, a head in JSON
{boxes: [{n, at, cell}]}, then for each grid eleven channels (the sky's four, the lamps' three and which share of them burns by day, their way's three), each by itself, every byte its step from what the points before it
(along x and y, or z) lead one to expect; all of it gzipped."""
import gzip, json, os, struct, subprocess, sys, time
import numpy as np
from scipy.ndimage import gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/build'
BOXES = json.load(open(f'{H}/boxes.json'))            # name: [x0, y0, z0, x1, y1, z1, cell]
# rooms open to one side only, which the late sun's low bright sky reaches though they see little of the sky overhead: there what is dim is lifted further, to
# what his picture shows (FPT's arcade, IMG_5143: its unlit ceiling is the lightest thing in it). In a frame of their own: where it stands, how it is turned, along and into it, heights; then how light and how flat
ROOMS = {'office': [((-112.17, -35.67), 26.95, (-1.5, 38.5), (-0.8, 6.5), (-3.2, 2.2), 0.62, 0.12)]}
def edge(v, a, b, m=1.5): t = np.clip((v - a) / m, 0, 1) * np.clip((b - v) / m, 0, 1); return t * t * (3 - 2 * t)
want = sys.argv[1:]; t = time.time()
subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', f'{H}/park.c', '-lm', '-o', f'{B}/park'], check=True)
heads, raws = [], []
for name, (x0, y0, z0, x1, y1, z1, cell) in BOXES.items():
    nx, ny, nz = round((x1 - x0) / cell), round((y1 - y0) / cell), round((z1 - z0) / cell); f = f'{B}/{name}.bin'
    if name in want or not want or not os.path.exists(f): subprocess.run([f'{B}/park', f'{B}/park.bin', f, *map(str, (nx, ny, nz, x0, y0, z0, cell, int(os.environ.get('RAYS', 144)), 3))], check=True, stderr=subprocess.DEVNULL)
    g = np.fromfile(f, np.float32).reshape(nz, ny, nx, 20); a, b = g[..., 0], g[..., 1:4]
    # (the eye opens up under a roof: what is dim is lifted, by the root of how dim it is)
    lift = np.clip((np.clip(a, 1e-4, None) / 0.675) ** -0.62, 1, 4.4) * 1.08
    for (ox, oz), dg, us, vs, ys, k, gm in ROOMS.get(name, []):
        X, Y_, Z_ = x0 + (np.arange(nx) + 0.5) * cell, y0 + (np.arange(ny) + 0.5) * cell, z0 + (np.arange(nz) + 0.5) * cell; Zg, Yg, Xg = np.meshgrid(Z_, Y_, X, indexing='ij'); an = np.radians(dg); U_, V_ = (Xg - ox) * np.cos(an) + (Zg - oz) * np.sin(an), -(Xg - ox) * np.sin(an) + (Zg - oz) * np.cos(an)
        w = edge(U_, *us) * edge(V_, *vs, 1.0) * edge(Yg, *ys, 0.6); lift = lift * (1 - w) + k * (np.clip(a, 1e-3, None) / 0.675) ** gm / np.clip(a, 1e-3, None) * w
    a, b = a * lift, b * lift[..., None]
    sky = np.concatenate([np.clip(a, 0, 1)[..., None], np.clip((b + 1) / 2, 0, 1)], -1)
    la = np.clip(g[..., [4, 8, 12]], 0, None); lamp = np.sqrt(np.clip(la / 6, 0, 1))
    way = np.stack([g[..., 5 + c] + g[..., 9 + c] + g[..., 13 + c] for c in range(3)], -1) / np.maximum(2 * la.sum(-1, keepdims=True), 1e-5); way *= np.clip(la.sum(-1, keepdims=True) * 400, 0, 1); way = (way / np.maximum(1, np.linalg.norm(way, axis=-1, keepdims=True)) + 1) / 2
    # which share comes from lamps that burn by day: of what falls straight there, and where nothing does, of what falls round about
    d, al, day, hold = g[..., 17].copy(), g[..., 18].copy(), np.zeros_like(a), np.zeros_like(a)
    for s in (0, 1.2, 3, 7, 16): D, Q_ = (gaussian_filter(d, s), gaussian_filter(al, s)) if s else (d, al); w = (1 - hold) * np.clip(Q_ / 4e-3, 0, 1); day += w * D / np.maximum(Q_, 1e-9); hold += w
    day = np.clip(day / np.maximum(hold, 1e-6), 0, 1)
    n0 = len(raws)
    for ch, step in [(sky[..., i], 3) for i in range(4)] + [(lamp[..., i], 2) for i in range(3)] + [(day, 15)] + [(way[..., i], 8) for i in range(3)]:
        q = np.clip(np.round(ch * 255 / step) * step, 0, 255).astype(np.int32); W = np.zeros_like(q); W[:, :, 1:] = q[:, :, :-1]
        Q = np.zeros_like(q); Q[:, 1:] = q[:, :-1]; Q[1:, 0] = q[:-1, 0]; R = np.zeros_like(q); R[:, 1:, 1:] = q[:, :-1, :-1]; R[1:, 0, 1:] = q[:-1, 0, :-1]
        p = np.maximum(np.minimum(W, Q), np.minimum(np.maximum(W, Q), W + Q - R)); p[:, :, 0] = Q[:, :, 0]; p[0, 0, 1:] = W[0, 0, 1:]
        raws.append(((q - p) & 255).astype(np.uint8).tobytes())
    heads.append({'n': [nx, ny, nz], 'at': [x0, y0, z0], 'cell': cell}); print(f'{name}: {nx}×{ny}×{nz} · {len(gzip.compress(b"".join(raws[n0:]), 9)) / 1024:.0f} kB · {time.time() - t:.0f} s', flush=True)
head = json.dumps({'boxes': heads}).encode(); out = f'{H}/../../world/light.bin'; open(out, 'wb').write(gzip.compress(struct.pack('<I', len(head)) + head + b''.join(raws), 9))
print(f'world/light.bin · {os.path.getsize(out) / 1024:.0f} kB')
