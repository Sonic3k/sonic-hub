"""The morning's light on his fitted sheet, as the photographs have it. Near the wall it is grey, by the window the sky lies on it, violet; its side towards the room is darker than the light worked out for it (bake.py)
says. So the room was drawn from where IMG_4537, IMG_4538 and IMG_4539 were taken, and laid beside them: how much lighter and of what colour the sheet is in the photograph, wherever both show nothing but sheet, broad
and from the three together (one alone has the gloss it shows from there in it).

    python3 flat.py <folder with the photographs> <cams.json> <folder with the room drawn from there: r_IMG_4537.png …>     → flat.json: on its top (along x, along z), its side towards the room (along x, up) and the one at
                                                                                                                             the foot (along z, up), these by the fold, by how much more light comes there (red, green, blue): pack.py

Drawn with the light as it is without flat.json; the photographs are not in the repository."""
import json, os, sys
import cv2, numpy as np
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'cloth'))
from heap import BED, NAMES, View, own

X0, X1, Z0, Z1, Y0, FINE = .19, 2.1, .705, 2.076, .33, .02; lum = lambda c: c @ np.array([.3, .5, .2])
light = lambda im: (lambda x: x / (2.25 * (np.maximum(lum(x), 1e-6) / 2.25) ** (.3 / 1.3))[..., None])((lambda y: y / (1 - .8 * y))(np.clip(np.where(im <= 10.31, im / 255 / 12.92, ((np.maximum(im, 0) / 255 + .055) / 1.055) ** 2.4), 1e-5, .97)))          # (a picture as light again: lit.js: FILM)


def pieces():
    """everything of cloth that lies on the sheet"""
    import struct, zlib
    b = open(os.path.join(HERE, '..', '..', 'world', 'cloth.bin'), 'rb').read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n]); z = np.frombuffer(zlib.decompress(b[8 + n:]), np.uint8); o = 0
    for k, s in h['sheets'].items():
        w, hh = s['nu'] + 1, s['nv'] + 1; m = w * hh * 3; d = (z[o:o + m].astype(np.uint16) | (z[o + m:o + 2 * m].astype(np.uint16) << 8)).astype(np.int16).astype(np.int64).reshape(3, hh, w); o += 2 * m + (w * hh if s['holes'] else 0)
        if k in ('heap', 'pillow', 'left', 'left_under', 'cuff', 'cuff_in', 'towel', 'pillow_top2', 'pillow_bot2'): yield np.cumsum(np.cumsum(d, 1), 2).transpose(1, 2, 0) * h['step'] + np.array(s['at'])


if __name__ == '__main__':
    C = json.load(open(sys.argv[2])); g = lambda a, b: np.arange(a + FINE / 2, b, FINE); x, z, y = g(X0, X1), g(Z0, Z1), g(Y0, BED - .012); lay = list(pieces())
    sides = dict(top=(np.stack(np.broadcast_arrays(x, BED, z[:, None]), -1)), front=np.stack(np.broadcast_arrays(x, y[:, None], Z1 + .006), -1), foot=np.stack(np.broadcast_arrays(X1 + .006, y[:, None], z), -1)); logs = {k: [] for k in sides}
    for n in NAMES:
        V = View(sys.argv[1], C['IMG_' + n], n); r = cv2.imread(os.path.join(sys.argv[3], f'r_IMG_{n}.png')); r = cv2.resize(r, (V.w, V.h), interpolation=cv2.INTER_CUBIC); P, R = [light(i[..., ::-1].astype(np.float64)) for i in (V.im, r)]
        # nothing but sheet: none of what lies on it, nothing black, nothing that is not blue, in either
        no = np.zeros((V.h, V.w), np.uint8)
        for q in lay:
            a, b = V.at(q); p = np.stack([a, b], -1)
            for j in range(q.shape[0] - 1):
                for i in range(0, q.shape[1] - 1, 2): e = min(i + 2, q.shape[1] - 1); cv2.fillConvexPoly(no, np.round(np.array([p[j, i], p[j, e], p[j + 1, e], p[j + 1, i]])).astype(np.int32), 255)
        no = cv2.dilate(no, np.ones((9, 9), np.uint8)) > 0
        for i in (P, R): m = cv2.GaussianBlur(i, (0, 0), 2); dark = lum(m) < .012; no |= cv2.dilate((dark | (m[..., 0] > 1.05 * m[..., 1]) | (m[..., 2] < .86 * m[..., 1])).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0
        w = (~no).astype(np.float64); soft = lambda i: cv2.GaussianBlur(i * w[..., None], (0, 0), 3) / np.maximum(cv2.GaussianBlur(w, (0, 0), 3), 1e-3)[..., None]; l = np.log(np.maximum(soft(P), 1e-5)) - np.log(np.maximum(soft(R), 1e-5))
        for k, q in sides.items():
            a, b = V.at(q); inside = (a > 3) & (b > 3) & (a < V.w - 4) & (b < V.h - 4) & ((V.p - q) @ dict(top=[0, 1, 0], front=[0, 0, 1], foot=[1, 0, 0])[k] > .05); get = lambda i: cv2.remap(i.astype(np.float32), own(a), own(b), cv2.INTER_LINEAR); ok = inside & (get(w) > .97); v = np.where(ok[..., None], get(l), 0); logs[k].append((ok, v)); print(n, k, '%d %% of it seen' % (100 * ok.mean()), np.exp(np.median(v[ok], axis=0)).round(2) if ok.any() else '')
    out = {}
    for k, L in logs.items():
        # (one photograph is lighter than another all over: only what differs from place to place counts, and the middle of the three)
        base = {i: np.median(v[ok], axis=0) for i, (ok, v) in enumerate(L) if ok.mean() > .04}; mid = np.mean(list(base.values()), axis=0); W = np.zeros(L[0][0].shape); S = np.zeros((*W.shape, 3))
        for i, b in base.items(): ok, v = L[i]; W += ok; S += np.where(ok[..., None], np.clip(v - b, -.8, .8), 0)
        near = (.08 / FINE, .08 / FINE) if k == 'top' else (.8, .9); blur = lambda i: nd.gaussian_filter(i, (*near, 0)[:i.ndim], mode='nearest'); f = blur(S) / np.maximum(blur(W), 1e-9)[..., None]; far = nd.gaussian_filter(S, (3, .12 / FINE, 0)) / np.maximum(nd.gaussian_filter(W, (3, .12 / FINE)), 1e-9)[..., None]
        sure = np.clip(blur(W) / .3, 0, 1)[..., None]; f = np.exp(mid + np.clip(f * sure + far * (1 - sure), -.6, .6)); step = .1 if k == 'top' else FINE; jj, ii = np.linspace(0, W.shape[0] - 1, int(round((W.shape[0] - 1) * FINE / .1)) + 1 if k == 'top' else W.shape[0]), np.linspace(0, W.shape[1] - 1, int(round((W.shape[1] - 1) * FINE / step)) + 1)
        q = np.stack([nd.map_coordinates(f[..., c], np.meshgrid(jj, ii, indexing='ij'), order=1, mode='nearest') for c in range(3)], -1); out[k] = dict(n=[len(ii), len(jj)], by=np.round(q, 3).reshape(-1).tolist()); print(k, 'in the middle', np.exp(mid).round(3), 'from', q.min((0, 1)).round(2), 'to', q.max((0, 1)).round(2))
    out['box'] = [X0 + FINE / 2, X1 - FINE / 2, Z0 + FINE / 2, Z1 - FINE / 2, Y0 + FINE / 2, float(y[-1])]; json.dump(out, open(os.path.join(HERE, 'flat.json'), 'w'), separators=(',', ':'))
