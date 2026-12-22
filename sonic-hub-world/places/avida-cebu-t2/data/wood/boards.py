"""How much lighter or darker each board of his floor is than the rest, read off the first evening's pictures (IMG_4521, IMG_4522, IMG_4523, IMG_4526, IMG_4527): each laid
back on the floor by its camera, the bare floor in it found by its colour, and its light written as a smooth sheet for each picture and one number for each board, all of it solved at once.
The boards' own grid was read off the same pictures: rows of 18.5 cm from z = 2.806, boards of 93.7 cm, every other row half a board on (x = 0.863 and 1.327).

    python3 boards.py <folder with the photographs> <cams.json>     → the table in ../../room.js (BOARDS.tone, in hundredths)

The photographs are not in the repository."""
import json, sys
import cv2, numpy as np
from scipy.interpolate import BSpline
from scipy.ndimage import gaussian_filter as gf
from scipy.sparse import coo_matrix, identity, vstack
from scipy.sparse.linalg import lsqr
import wardrobe as wd

ROW, Z0, LONG, X = .1852, 2.806, .937, (.863, 1.327); NAMES = ('4521', '4527', '4522', '4526', '4523'); AREA = (.6, 3.2, 1.9, 6.5)


def bare(I, ok):
    """where the bare floor is: warm, not too dark, no thing's edge near"""
    l, r, b = I @ wd.Y, I[..., 2] / np.maximum(I[..., 1], 1e-4), I[..., 0] / np.maximum(I[..., 1], 1e-4); w = ok & (r > 1.08) & (r < 1.6) & (b < .8) & (b > .3) & (l > np.median(l[ok & (l > .05)]) * .22)
    return cv2.morphologyEx(cv2.erode(w.astype(np.uint8), np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((31, 31), np.uint8)) > 0


def waves(v, lo, hi, step=.65):
    n = max(2, int(np.ceil((hi - lo) / step))); t = np.r_[[lo] * 3, np.linspace(lo, hi, n + 1), [hi] * 3]; return np.stack([BSpline(t, np.eye(n + 3)[i], 3, extrapolate=False)(np.clip(v, lo + 1e-6, hi - 1e-6)) for i in range(n + 3)], 1)


if __name__ == '__main__':
    wd.PHOTOS, wd.CAMS = sys.argv[1], json.load(open(sys.argv[2])); x0, x1, z0, z1 = AREA; xx, zz = np.meshgrid(np.arange(x0 + .001, x1, .002), np.arange(z0 + .001, z1, .002)); r = np.floor((zz - Z0) / ROW).astype(int); s = (xx - np.where(r % 2 == 0, *X)) / LONG; c = np.floor(s).astype(int); part = ((s - c) * 8).astype(int); fz = (zz - Z0) / ROW - r; D = []
    for k, n in enumerate(NAMES):
        I, ok = wd.take(n, np.stack([xx, 0 * xx, zz], -1)); w = bare(I, ok) & (xx < 3.05) & (fz > .06) & (fz < .94) & ((n != '4523') | (zz < 5.02)); key = ((r + 50) * 10000 + (c + 20) * 100 + part * 2 + (fz > .5))[w]; l, a, b = np.log(np.maximum(I[w], 1e-3)), xx[w], zz[w]; o = np.argsort(key, kind='stable'); key, l, a, b = key[o], l[o], a[o], b[o]; cut = np.r_[0, np.flatnonzero(np.diff(key)) + 1, len(key)]
        D += [(k, key[i] // 10000 - 50, key[i] % 10000 // 100 - 20, a[i:j].mean(), b[i:j].mean(), np.median(l[i:j], 0) @ wd.Y) for i, j in zip(cut[:-1], cut[1:]) if j - i >= 700]
    D = np.array(D); boards = sorted({(int(q[1]), int(q[2])) for q in D}); at = {b: i for i, b in enumerate(boards)}; Bx, Bz = waves(D[:, 3], x0, x1), waves(D[:, 4], z0, z1); nb = Bx.shape[1] * Bz.shape[1]; N = len(boards); K = N + nb * len(NAMES); T = np.zeros((len(D), K)); y = D[:, 5] - D[:, 5].mean(); w = np.ones(len(D))
    for i, q in enumerate(D): T[i, at[(int(q[1]), int(q[2]))]] = 1; T[i, N + nb * int(q[0]):N + nb * (int(q[0]) + 1)] = np.outer(Bz[i], Bx[i]).ravel()
    A = coo_matrix(T).tocsr(); hold = vstack([identity(K) * .02, coo_matrix((np.full(N, .25), (range(N), range(N))), shape=(N, K))])
    for _ in range(8): x = lsqr(vstack([A.multiply(w[:, None]), hold]).tocsr(), np.r_[y * w, np.zeros(K + N)], iter_lim=900)[0]; w = 1 / np.sqrt(1 + ((A @ x - y) / .03) ** 2)
    t = x[:N] - np.median(x[:N]); n = {b: int(((D[:, 1] == b[0]) & (D[:, 2] == b[1])).sum()) for b in boards}; print('left over', round(float(np.median(np.abs(A @ x - y))), 4))
    print([[int(round(100 * float(np.clip(t[at[(i, j)]], -.11, .11)))) if n.get((i, j), 0) >= 12 else None for j in (-1, 0, 1)] for i in range(-3, 10)])
