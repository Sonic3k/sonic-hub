"""python3 nets.py <name> : the net one walks on, from the shapes of the sets that share a plot → ../out/<name>.net (gzip: 'NETS', a JSON head, two layers of bytes)"""
import sys, ctypes, json, gzip, struct, numpy as np, bake, school; from common import G0, Kit
from town import inring
_l = ctypes.CDLL('/home/claude/nbn/make/net.so'); fp = np.ctypeslib.ndpointer(np.float32, flags='C'); up = np.ctypeslib.ndpointer(np.uint8, flags='C'); _l.net.argtypes = [ctypes.c_int, fp, up, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_int, ctypes.c_int, up, fp, ctypes.c_int, up, up, up]; _l.net.restype = None
SOFT = ('leaves', 'bangla', 'frond', 'rfrond', 'fanleaf', 'fan', 'flag', 'lit')                                 # what one walks through or under
def tall(F, rings, cell=2., S=4):
    """how high what stands there is, by cells of 2 m, a letter each (A: open): the light the city works out round the plot minds it"""
    R = np.concatenate(rings); x0, z0 = np.floor(R.min(0) / cell) * cell; W, H = (np.ceil((R.max(0) - [x0, z0]) / cell)).astype(int); g = np.zeros((H * S, W * S), np.float32); q = cell / S
    for t in F: 
        a, b, c = t[:, 0], t[:, 1], t[:, 2]; ar = np.abs((b[:, 0] - a[:, 0]) * (c[:, 2] - a[:, 2]) - (b[:, 2] - a[:, 2]) * (c[:, 0] - a[:, 0])) / 2
        for i in np.nonzero((ar > .3) & (t[..., 1].min(1) > 2.4))[0]:
            P = (t[i][:, [0, 2]] - [x0, z0]) / q; u0, v0 = np.maximum(np.floor(P.min(0)).astype(int), 0); u1, v1 = np.ceil(P.max(0)).astype(int); u1, v1 = min(u1, W * S), min(v1, H * S)
            if u1 <= u0 or v1 <= v0: continue
            U, V = np.meshgrid(np.arange(u0, u1) + .5, np.arange(v0, v1) + .5); d = (P[1, 0] - P[0, 0]) * (P[2, 1] - P[0, 1]) - (P[1, 1] - P[0, 1]) * (P[2, 0] - P[0, 0]); e = ((U - P[0, 0]) * (P[2, 1] - P[0, 1]) - (V - P[0, 1]) * (P[2, 0] - P[0, 0])) / d; f = ((V - P[0, 1]) * (P[1, 0] - P[0, 0]) - (U - P[0, 0]) * (P[1, 1] - P[0, 1])) / d
            m = (e >= -1e-3) & (f >= -1e-3) & (e + f <= 1.001); y = t[i, 0, 1] + e * (t[i, 1, 1] - t[i, 0, 1]) + f * (t[i, 2, 1] - t[i, 0, 1]); G = g[v0:v1, u0:u1]; G[m] = np.maximum(G[m], y[m])
    k = g.reshape(H, S, W, S).transpose(0, 2, 1, 3).reshape(H, W, -1); n = (k > 0).sum(-1); h = np.where(n >= S * S / 2, k.sum(-1) / np.maximum(n, 1), 0).round().clip(0, 60).astype(int); h[h < 3] = 0
    return dict(x=float(x0), z=float(z0), cell=cell, rows=[''.join(chr(65 + v) for v in r) for r in h])
def make(name, sets, rings, seeds, s=.25, tight=()):
    """tight: [x0, z0, x1, z1] in the school's own metres where he may brush along the walls: narrow doors and stairs"""
    F, L = [], []
    for n in sets:
        m = bake.done(n); t = m['P'][m['T']].astype(np.float32); t[..., 1] -= G0; e = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); up_ = e[:, 1] / (np.linalg.norm(e, axis=1) + 1e-12); base = np.array([q.split('#')[0] for q in m['mats']])[m['M']]; soft = np.isin(base, SOFT); ext = (t.max(1) - t.min(1)); f = ((up_ > .72) & ~soft & (t[..., 1].max(1) > -.16)).astype(np.uint8) | ((~soft).astype(np.uint8) * 2); F.append(t); L.append(f)
    t = np.concatenate(F); f = np.concatenate(L); R = np.concatenate(rings); x0, z0 = np.floor(R.min(0) - .5); x1, z1 = np.ceil(R.max(0) + .5); W, H = int((x1 - x0) / s), int((z1 - z0) / s); X, Z = np.meshgrid(x0 + (np.arange(W) + .5) * s, z0 + (np.arange(H) + .5) * s); mask = np.zeros((H, W), bool)
    for r in rings: mask |= inring(r, X, Z)
    c, q = np.cos(np.deg2rad(school.RY)), np.sin(np.deg2rad(school.RY)); U, V = (X - school.OX) * c - (Z - school.OZ) * q, (X - school.OX) * q + (Z - school.OZ) * c; tg = np.zeros((H, W), bool)
    for a in tight: tg |= (U > a[0]) & (U < a[2]) & (V > a[1]) & (V < a[3])
    low, up2 = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8); sd = np.array(seeds, np.float32).reshape(-1, 3); _l.net(len(t), np.ascontiguousarray(t.reshape(-1, 9)), f, x0, z0, s, W, H, np.ascontiguousarray(mask.astype(np.uint8)), np.ascontiguousarray(sd), len(sd), np.ascontiguousarray(tg.astype(np.uint8)), low, up2)
    hi = None if 'fly' in name else tall([t[(f & 1) > 0] for t, f in zip(F, L)], rings); head = json.dumps(dict(x=x0, z=z0, s=s, w=W, h=H, up=bool(up2.any()), tall=hi)).encode(); b = gzip.compress(b'NETS' + struct.pack('<I', len(head)) + head + low.tobytes() + (up2.tobytes() if up2.any() else b''), 9, mtime=0); open(f'{bake.OUT}/{name}.net', 'wb').write(b); print(name, W, H, 'open', round(float((low > 1).sum()) * s * s), 'm², above', round(float((up2 > 1).sum()) * s * s), 'm²,', len(b) // 1000, 'kB'); return low, up2, (x0, z0, s)
TIGHT = ((-2.1, 20.8, -.05, 27.4), *((x, 28.4, x + 1.2, 29.7) for x in (6.7, 13.2)), *((19.6, z, 20.9, z + 1.2) for z in (9.6, 14.66, 16.9, 21.96)))      # the stair with the gallery beside its head; the doors of the class-rooms under tin (school.py: rowhouse)
if __name__ == '__main__':
    import rings as R, cv2
    P = lambda u, v, y=.0: (*(lambda q: (q[0], y, q[1]))(R.loc([(u, v)])[0]),)
    for e in sys.argv[1:] or ('98', '11', '14'):
        low, u2, at = make('nbn' + e, ['nbn' + e], [R.NBN], [P(35, 2.5), P(5, 15)], .15, TIGHT); im = np.zeros((*low.shape, 3), np.uint8); im[low == 1] = (60, 60, 60); im[low > 1] = np.stack([np.full((low > 1).sum(), 120), np.clip(low[low > 1].astype(int) * 1, 0, 255), 255 - np.clip(low[low > 1].astype(int) * 2, 0, 255)], 1); im[u2 > 1] = (255, 160, 40); cv2.imwrite(f'../shots/net{e}.png', cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
